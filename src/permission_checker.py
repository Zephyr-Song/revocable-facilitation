"""Deterministic authority gate for Revocable Facilitation Authority.

Pure Python, no simulator dependency. Every proposed robot intervention must
pass through PermissionChecker.decide() before any action is dispatched.

Design constraints (from the project brief):
  - Permissions: INVITE_CONTRIBUTION, INTERRUPT, CHANGE_TOPIC, SUMMARIZE
  - Grant and restore require unanimous private approval of the whole roster.
  - Any single member may challenge (pause) or revoke a permission.
  - Revocation clears current + queued actions and forbids auto-resumption.
  - A member's refusal of a named prompt or directed gaze overrides collective
    permission, always.
  - Refusals are never announced publicly; written contributions are
    unattributed in the public event stream.
  - Unresolved objections are kept only with participant approval.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from typing import Callable, Iterable


class Permission(Enum):
    INVITE_CONTRIBUTION = "invite_contribution"
    INTERRUPT = "interrupt"
    CHANGE_TOPIC = "change_topic"
    SUMMARIZE = "summarize"


class AuthorityState(Enum):
    NEVER_GRANTED = "never_granted"
    ACTIVE = "active"
    PAUSED = "paused"
    REVOKED = "revoked"


class Decision(Enum):
    ALLOW = "allow"
    DENY = "deny"


class DenyReason(Enum):
    NO_GRANT = "no_grant"
    PAUSED = "paused"
    REVOKED = "revoked"
    INDIVIDUAL_REFUSAL = "individual_refusal"
    TARGET_REFUSED = "target_refused"


@dataclass(frozen=True)
class ProposedAction:
    """A single intervention the robot proposes to execute."""

    permission: Permission
    actor: str  # usually "robot"
    target: str | None = None  # member name, if the action singles someone out
    named_prompt: bool = False
    directed_gaze: bool = False


@dataclass(frozen=True)
class Verdict:
    decision: Decision
    reason: DenyReason | None = None
    detail: str = ""


@dataclass
class _PermissionRecord:
    state: AuthorityState = AuthorityState.NEVER_GRANTED
    approvals: set[str] = field(default_factory=set)
    paused_by: str | None = None
    revoked_by: str | None = None


@dataclass
class Objection:
    member: str
    text: str
    approved_for_record: bool = False


class PermissionChecker:
    """Stateful, deterministic gate with an append-only research event log.

    The same sequence of calls always yields the same decisions, given the
    same roster and clock. All state changes are logged with a visibility tag
    so private events (refusals, individual votes) can be analysed without
    ever being rendered on the shared display.
    """

    def __init__(self, roster: Iterable[str], clock: Callable[[], float] | None = None):
        self.roster = frozenset(roster)
        if not self.roster:
            raise ValueError("roster must not be empty")
        self._clock = clock or (lambda: 0.0)
        self._records = {p: _PermissionRecord() for p in Permission}
        self._refusals: set[str] = set()  # members who refused attention
        self._queue: list[ProposedAction] = []
        self._current: ProposedAction | None = None
        self._objections: list[Objection] = []
        self._events: list[dict] = []
        self._seq = 0

    # ------------------------------------------------------------------
    # Event log
    # ------------------------------------------------------------------
    def _log(self, kind: str, visibility: str, **payload) -> None:
        self._seq += 1
        self._events.append(
            {
                "seq": self._seq,
                "t": self._clock(),
                "kind": kind,
                "visibility": visibility,  # "public" | "private" | "research"
                **payload,
            }
        )

    @property
    def events(self) -> list[dict]:
        return list(self._events)

    def public_events(self) -> list[dict]:
        """Events safe to render on the shared permission display."""
        return [e for e in self._events if e["visibility"] == "public"]

    def research_events(self) -> list[dict]:
        """Full stream for interaction-log analysis; never shown to participants."""
        return list(self._events)

    # ------------------------------------------------------------------
    # Authority state transitions
    # ------------------------------------------------------------------
    def grant(self, permission: Permission, approvals: Iterable[str]) -> bool:
        """Unanimous private approval from the entire roster is required."""
        approvals = set(approvals)
        unknown = approvals - self.roster
        if unknown:
            raise ValueError(f"unknown members in approvals: {sorted(unknown)}")
        record = self._records[permission]
        self._log(
            "grant_attempt",
            "private",
            permission=permission.value,
            approvers=sorted(approvals),
        )
        if approvals != self.roster:
            self._log(
                "grant_failed",
                "private",
                permission=permission.value,
                reason="not_unanimous",
            )
            return False
        if record.state in (AuthorityState.PAUSED, AuthorityState.REVOKED):
            # A paused/revoked permission cannot be silently re-granted.
            self._log(
                "grant_failed",
                "private",
                permission=permission.value,
                reason="requires_explicit_restore",
            )
            return False
        record.approvals = approvals
        record.state = AuthorityState.ACTIVE
        self._log("grant", "public", permission=permission.value)
        return True

    def challenge(self, permission: Permission, member: str) -> bool:
        """Any member may pause an active permission for review."""
        self._assert_member(member)
        record = self._records[permission]
        if record.state != AuthorityState.ACTIVE:
            self._log(
                "challenge_ignored",
                "private",
                permission=permission.value,
                member=member,
                state=record.state.value,
            )
            return False
        record.state = AuthorityState.PAUSED
        record.paused_by = member
        self._log("challenge", "public", permission=permission.value)
        self._log("challenge_detail", "private", permission=permission.value, member=member)
        self._pause_interventions(f"challenge:{permission.value}")
        return True

    def revoke(self, permission: Permission, member: str) -> bool:
        """Any member may revoke. Stops current + queued actions, no auto-resume."""
        self._assert_member(member)
        record = self._records[permission]
        previous = record.state
        record.state = AuthorityState.REVOKED
        record.revoked_by = member
        record.approvals = set()
        self._log("revoke", "public", permission=permission.value)
        self._log(
            "revoke_detail",
            "private",
            permission=permission.value,
            member=member,
            previous_state=previous.value,
        )
        self._clear_queue(f"revocation:{permission.value}")
        return True

    def restore(self, permission: Permission, approvals: Iterable[str]) -> bool:
        """Explicit unanimous agreement before a revoked/paused permission returns."""
        approvals = set(approvals)
        unknown = approvals - self.roster
        if unknown:
            raise ValueError(f"unknown members in approvals: {sorted(unknown)}")
        record = self._records[permission]
        self._log(
            "restore_attempt",
            "private",
            permission=permission.value,
            approvers=sorted(approvals),
        )
        if approvals != self.roster:
            self._log(
                "restore_failed",
                "private",
                permission=permission.value,
                reason="not_unanimous",
            )
            return False
        record.state = AuthorityState.ACTIVE
        record.approvals = approvals
        record.paused_by = None
        record.revoked_by = None
        self._log("restore", "public", permission=permission.value)
        return True

    # ------------------------------------------------------------------
    # Individual control over public attention
    # ------------------------------------------------------------------
    def record_refusal(self, member: str) -> None:
        """Mark a member as refusing attention. Never announced publicly."""
        self._assert_member(member)
        self._refusals.add(member)
        self._log("refusal", "private", member=member)

    def clear_refusal(self, member: str) -> None:
        self._assert_member(member)
        self._refusals.discard(member)
        self._log("refusal_cleared", "private", member=member)

    def submit_written_contribution(self, member: str, text: str) -> None:
        """Unattributed contribution: author is stored privately only."""
        self._assert_member(member)
        self._log("written_contribution", "private", member=member, text=text)
        self._log("written_contribution", "public", text=text)

    # ------------------------------------------------------------------
    # The deterministic gate
    # ------------------------------------------------------------------
    def decide(self, action: ProposedAction) -> Verdict:
        """Pure decision, no side effects. Call before EVERY robot action."""
        record = self._records[action.permission]

        if record.state == AuthorityState.NEVER_GRANTED:
            return Verdict(Decision.DENY, DenyReason.NO_GRANT, "permission never granted")
        if record.state == AuthorityState.REVOKED:
            return Verdict(Decision.DENY, DenyReason.REVOKED, "permission revoked")
        if record.state == AuthorityState.PAUSED:
            return Verdict(Decision.DENY, DenyReason.PAUSED, "review pending")

        # Individual refusal is a hard override of collective permission, but
        # scoped to *public attention*: named prompts and directed gaze. A
        # general, non-targeted intervention (e.g. a written summary to all)
        # remains allowed, because it exposes no one individually.
        if action.target and action.target in self._refusals:
            return Verdict(
                Decision.DENY,
                DenyReason.TARGET_REFUSED,
                f"target {action.target} refused attention",
            )
        if (action.named_prompt or action.directed_gaze) and self._refusals:
            refusing = sorted(self._refusals)
            return Verdict(
                Decision.DENY,
                DenyReason.INDIVIDUAL_REFUSAL,
                "named prompt / directed gaze blocked because "
                f"{', '.join(refusing)} refused attention",
            )

        return Verdict(Decision.ALLOW)

    def dispatch(self, action: ProposedAction) -> Verdict:
        """Decide, and if allowed, mark as current and log publicly."""
        verdict = self.decide(action)
        self._log(
            "decision",
            "research",
            permission=action.permission.value,
            target=action.target,
            named_prompt=action.named_prompt,
            directed_gaze=action.directed_gaze,
            decision=verdict.decision.value,
            reason=verdict.reason.value if verdict.reason else None,
        )
        if verdict.decision == Decision.ALLOW:
            self._current = action
            self._log("intervention", "public", permission=action.permission.value)
        return verdict

    def complete_current(self) -> None:
        self._current = None
        self._log("intervention_complete", "public")

    # ------------------------------------------------------------------
    # Queue semantics: revocation must stop current and queued actions
    # ------------------------------------------------------------------
    def enqueue(self, action: ProposedAction) -> None:
        self._queue.append(action)
        self._log("enqueue", "research", permission=action.permission.value)

    def _clear_queue(self, reason: str) -> None:
        dropped = len(self._queue)
        self._queue.clear()
        self._current = None
        self._log("queue_cleared", "public", dropped=dropped, reason=reason)

    def _pause_interventions(self, reason: str) -> None:
        """Challenge semantics: pause review, drop queued/current actions."""
        self._clear_queue(reason)

    @property
    def pending(self) -> list[ProposedAction]:
        return list(self._queue)

    @property
    def current(self) -> ProposedAction | None:
        return self._current

    # ------------------------------------------------------------------
    # Unresolved objections
    # ------------------------------------------------------------------
    def add_objection(self, member: str, text: str, approved_for_record: bool = False) -> None:
        self._assert_member(member)
        self._objections.append(Objection(member, text, approved_for_record))
        self._log("objection_added", "private", member=member, approved=approved_for_record)

    def approve_objection(self, member: str, text: str) -> bool:
        """Participant explicitly approves retention in the final record."""
        for obj in self._objections:
            if obj.member == member and obj.text == text:
                obj.approved_for_record = True
                self._log("objection_approved", "private", member=member)
                return True
        return False

    def final_record_objections(self) -> list[dict]:
        return [
            {"member": o.member, "text": o.text}
            for o in self._objections
            if o.approved_for_record
        ]

    # ------------------------------------------------------------------
    # Helpers
    # ------------------------------------------------------------------
    def state_of(self, permission: Permission) -> AuthorityState:
        return self._records[permission].state

    def _assert_member(self, member: str) -> None:
        if member not in self.roster:
            raise ValueError(f"unknown member: {member}")
