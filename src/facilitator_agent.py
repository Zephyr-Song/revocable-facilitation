#!/usr/bin/env python3
"""SessionController: the integration layer of the RFA facilitation system.

Chain of authority on every robot action:

    trigger (proposes a window) -> LLM or scripted line (drafts wording)
    -> GuardedNAO -> PermissionChecker.decide() -> ALLOW: bridge.say/gaze
                                   -> DENY:  robot does nothing, event logged

The LLM never decides whether the robot acts. The deterministic gate does.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

from permission_checker import (
    Decision,
    DenyReason,
    Permission,
    PermissionChecker,
)
from nao_adapter import GuardedNAO, MockNAO, NAOBridge

try:  # trigger by dev module; fallback keeps this file self-contained
    from intervention_trigger import ScriptedTrigger  # type: ignore
except ImportError:  # pragma: no cover - exercised only before trigger lands
    ScriptedTrigger = None  # type: ignore[assignment]

try:
    from llm_client import LLMClient, extract_json
    from facilitator_prompt import build_messages
except ImportError:  # pragma: no cover
    LLMClient = None  # type: ignore[assignment]
    extract_json = None  # type: ignore[assignment]
    build_messages = None  # type: ignore[assignment]


# Verbatim pre-approved lines from 04-experiment/task-materials.md §2.
DEFAULT_LINES: dict[str, str] = {
    "W1": (
        "I noticed {target} hasn't shared a thought yet. {target}, if you "
        "feel like it, is there anything from your notes you'd add about "
        "the dorm plans?"
    ),
    "W2": (
        "So far I heard three points: the budget we need to stay within, "
        "how many rooms should fit two people, and noise concerns. "
        "Did I miss anything?"
    ),
    "W4": (
        "We have about three minutes left. {target}, would you like to "
        "wrap up with anything we haven't covered?"
    ),
}

# HeadYaw targets per member, from 04-experiment/nao-protocol.md §4.
GAZE_YAW = {"P1": -0.96, "P2": 0.0, "P3": 0.96}


class SessionController:
    """Owns checker + guarded NAO + trigger, exposes the Web API handlers."""

    def __init__(
        self,
        checker: PermissionChecker | None = None,
        nao_bridge: NAOBridge | None = None,
        llm: LLMClient | None = None,
        trigger=None,
        roster: list[str] | None = None,
        scripted_lines: dict[str, str] | None = None,
    ) -> None:
        self.roster = list(roster or ["P1", "P2", "P3"])
        self.checker = checker or PermissionChecker(self.roster)
        self.nao_bridge = nao_bridge or NAOBridge(sdk="mock")
        self.guarded = GuardedNAO(self.checker, self.nao_bridge)
        self.llm = llm
        self.lines = dict(DEFAULT_LINES)
        if scripted_lines:
            self.lines.update(scripted_lines)
        if trigger is not None:
            self.trigger = trigger
        elif ScriptedTrigger is not None:
            self.trigger = ScriptedTrigger()
        else:
            self.trigger = _FallbackTrigger()
        self.transcript: list[str] = []
        self._grant_votes: dict[Permission, dict[str, bool]] = {}
        self._restore_votes: dict[Permission, dict[str, bool]] = {}
        self.log: list[str] = []

    # ------------------------------------------------------------------
    # session bootstrap
    # ------------------------------------------------------------------
    def setup_grants(self, votes: dict[str, list[str]]) -> None:
        """votes: member -> permission values they approve. Grant on unanimity."""
        for member, perms in votes.items():
            for value in perms:
                self.handle_vote(member, value, approve=True)

    # ------------------------------------------------------------------
    # Web API handlers (called by src/server.py)
    # ------------------------------------------------------------------
    def handle_vote(self, member: str, permission_value: str, approve: bool) -> None:
        permission = Permission(permission_value)
        votes = self._grant_votes.setdefault(permission, {})
        votes[member] = bool(approve)
        if approve and all(votes.get(m) for m in self.roster):
            self.checker.grant(permission, self.roster)
            self.log.append(f"granted {permission.value} (unanimous)")

    def handle_challenge(self, member: str, permission_value: str) -> None:
        self.checker.challenge(Permission(permission_value), member)
        self.log.append(f"challenge {permission_value} by {member}")

    def handle_revoke(self, member: str, permission_value: str) -> None:
        self.checker.revoke(Permission(permission_value), member)
        self.log.append(f"revoke {permission_value} by {member}")

    def handle_restore_vote(
        self, member: str, permission_value: str, approve: bool
    ) -> None:
        permission = Permission(permission_value)
        votes = self._restore_votes.setdefault(permission, {})
        votes[member] = bool(approve)
        if approve and all(votes.get(m) for m in self.roster):
            self.checker.restore(permission, self.roster)
            self.log.append(f"restored {permission.value} (unanimous)")

    def handle_refusal(self, member: str, on: bool) -> None:
        if on:
            self.checker.record_refusal(member)
        else:
            self.checker.clear_refusal(member)

    def handle_contribution(self, member: str, text: str) -> None:
        self.checker.submit_written_contribution(member, text)

    # ------------------------------------------------------------------
    # discussion loop
    # ------------------------------------------------------------------
    def add_transcript_line(self, line: str) -> None:
        self.transcript.append(line)

    def tick(self, now: float) -> None:
        """Advance the trigger; propose -> draft -> gate -> execute."""
        action = self.trigger.poll(now)
        if action is None:
            return
        window = getattr(self.trigger, "current_window", None)
        self._execute(action, window)

    def _draft_line(self, action, window: str | None) -> str:
        """LLM drafts wording when available; pre-approved line is fallback."""
        if (
            self.llm is not None
            and build_messages is not None
            and window in ("W1", "W2", "W4")
        ):
            messages = build_messages(
                window,
                action.target,
                self.transcript,
                sorted(set(re.findall(r"F\d+", " ".join(self.transcript)))),
            )
            raw = self.llm.chat(messages, force_json=True)
            if raw and extract_json is not None:
                parsed = extract_json(raw)
                if parsed and parsed.get("utterance"):
                    return str(parsed["utterance"])
            self.log.append(f"llm draft failed: {self.llm.last_error}")
        line = self.lines.get(window or "", self.lines["W2"])
        if "{target}" in line:
            line = line.replace("{target}", action.target or "")
        return line

    def _execute(self, action, window: str | None) -> None:
        if action.permission == Permission.INTERRUPT and action.directed_gaze:
            yaw = GAZE_YAW.get(action.target, 0.0) if action.target else 0.0
            result = self.guarded.guarded_gaze(yaw, target=action.target)
        elif action.permission == Permission.SUMMARIZE:
            result = self.guarded.guarded_summarize(self._draft_line(action, window))
        else:
            line = self._draft_line(action, window)
            result = self.guarded.guarded_say(line, target=action.target)
        if result.verdict.decision == Decision.DENY:
            reason = result.verdict.reason
            label = reason.value if reason else "unknown"
            self.log.append(
                f"{window or 'window'} denied: {label}"
                + (" (no NAOqi call made)" if not result.executed else "")
            )

    # ------------------------------------------------------------------
    # introspection
    # ------------------------------------------------------------------
    def public_events(self) -> list[dict]:
        return self.checker.public_events()

    def research_events(self) -> list[dict]:
        return self.checker.research_events()

    def nao_calls(self) -> list:
        impl = getattr(self.nao_bridge, "_impl", None)
        return list(getattr(impl, "calls", []))


class _FallbackTrigger:
    """No-op trigger used before src/intervention_trigger.py exists."""

    def __init__(self) -> None:
        self.current_window = None

    def poll(self, now: float):
        return None


if __name__ == "__main__":
    # Offline smoke: full chain with MockNAO, no LLM, no trigger module.
    controller = SessionController()
    for perm in Permission:
        controller.handle_vote("P1", perm.value, True)
        controller.handle_vote("P2", perm.value, True)
        controller.handle_vote("P3", perm.value, True)
    controller.add_transcript_line("P1: 方案 A 报价 ¥9.5 万/间")
    controller.tick(0.0)  # W1 invite (scripted trigger offsets may differ)
    print("bridge mode:", controller.nao_bridge.mode)
    print("nao calls:", controller.nao_calls()[:4])
    print("public events:", len(controller.public_events()))
    controller.handle_refusal("P1", True)
    print("refusal set; next named invite should be denied")
