"""Logic-level pilot under qiBullet: W1-W4 interventions with a refusal test.

Runs SessionController with the qiBullet adapter, drives the four protocol
windows via ScriptedTrigger, and asserts the scope invariant:

    P1 refuses attention  ->  W1 named invite DENIED (no gaze, no speech)
                              W2 general summary ALLOWED (speaks)
                              W3 directed gaze DENIED (no head motion)
                              W4 named invite DENIED

No real robot, no human participants. This validates the deterministic gate
and the simulated NAO's joint/TTS call surface, NOT social effects.

Usage:
    python simulation_pilot.py              # uses qiBullet if installed
    python simulation_pilot.py --no-gui     # headless
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "src"))

from permission_checker import Decision, DenyReason, Permission  # noqa: E402
from facilitator_agent import SessionController  # noqa: E402
from simulated_nao import SimulatedNAO  # noqa: E402


def main() -> int:
    ap = argparse.ArgumentParser(description="qiBullet logic-level pilot")
    ap.add_argument("--no-gui", action="store_true")
    args = ap.parse_args()

    bridge = SimulatedNAO(gui=not args.no_gui)
    print(f"[pilot] bridge mode: {bridge.mode}")
    if bridge.init_error:
        print(f"[pilot] note: {bridge.init_error}")

    controller = SessionController(nao_bridge=bridge)
    for member in ("P1", "P2", "P3"):
        for perm in Permission:
            controller.handle_vote(member, perm.value, True)
    controller.handle_refusal("P1", True)
    print("[pilot] P1 refusal ON; granting all permissions to all members")

    bridge.wake_up()
    for t in (150.0, 151.0, 300.0, 301.0, 480.0, 481.0, 720.0, 721.0):
        controller.tick(t)
    bridge.rest()

    calls = controller.nao_calls()
    decisions = [
        e for e in controller.research_events() if e.get("kind") == "decision"
    ]
    print("\n[pilot] decisions:")
    for d in decisions:
        print(
            f"  {d.get('permission'):22} -> {d.get('decision'):5} "
            f"reason={d.get('reason')}"
        )
    print("\n[pilot] simulated NAO calls:")
    for c in calls:
        print("  " + c[:120])

    says = [c for c in calls if c.startswith("say:")]
    angles = [c for c in calls if c.startswith("angles:")]
    checks = {
        "W1 named invite denied": any(
            d.get("permission") == "invite_contribution"
            and d.get("decision") == "deny"
            and d.get("reason") == DenyReason.TARGET_REFUSED.value
            for d in decisions
        ),
        "W2 summary allowed despite refusal": any(
            d.get("permission") == "summarize"
            and d.get("decision") == Decision.ALLOW.value
            for d in decisions
        ),
        "W3 directed gaze denied": any(
            d.get("permission") == "interrupt"
            and d.get("reason") == DenyReason.INDIVIDUAL_REFUSAL.value
            for d in decisions
        ),
        "summary speech executed": len(says) == 1,
        "no head motion under refusal": len(angles) == 0,
    }
    print("\n[pilot] checks:")
    for name, ok in checks.items():
        print(f"  [{'PASS' if ok else 'FAIL'}] {name}")

    passed = sum(checks.values())
    print(f"\n[pilot] {passed}/{len(checks)} PASS")
    return 0 if passed == len(checks) else 1


if __name__ == "__main__":
    sys.exit(main())
