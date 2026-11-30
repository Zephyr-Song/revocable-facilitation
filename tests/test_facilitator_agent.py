"""Gate 1 end-to-end tests: grant -> intervention -> challenge -> pause -> restore.

MockNAO only, no LLM (scripted trigger mode), no hardware, stdlib only.
Run: python -m unittest tests.test_facilitator_agent -v

If src/facilitator_agent.py is not importable yet (it is being written in
parallel), the whole suite SKIPS gracefully instead of failing.
"""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from permission_checker import (
    AuthorityState,
    DenyReason,
    Permission,
    PermissionChecker,
    ProposedAction,
)

_IMPORT_ERROR = "unknown import failure"
try:
    from facilitator_agent import SessionController  # type: ignore
except ImportError as _exc:
    SessionController = None
    _IMPORT_ERROR = str(_exc)

ROSTER = ["P1", "P2", "P3"]
ALL_PERMISSION_VALUES = [p.value for p in Permission]


def _skip_reason():
    return (
        "facilitator_agent not importable ("
        + _IMPORT_ERROR
        + "); it is being written in parallel -- run again once it exists"
    )


@unittest.skipIf(SessionController is None, _skip_reason())
class TestGate1EndToEnd(unittest.TestCase):
    def setUp(self):
        self.controller = SessionController()
        self.grant_all()

    def grant_all(self, controller=None):
        c = controller or self.controller
        votes = {m: list(ALL_PERMISSION_VALUES) for m in ROSTER}
        c.setup_grants(votes)

    def says(self, controller=None):
        return [x for x in (controller or self.controller).nao_calls() if x.startswith("say:")]

    def angles(self, controller=None):
        return [x for x in (controller or self.controller).nao_calls() if x.startswith("angles:")]

    def drain_windows(self, controller=None):
        # Works whether controller.tick polls once or loops until None.
        for t in (150.0, 151.0, 300.0, 301.0, 480.0, 481.0, 720.0, 721.0):
            (controller or self.controller).tick(t)

    # 1 -------------------------------------------------------------------
    def test_full_happy_path(self):
        self.controller.tick(150.0)  # W1
        self.assertTrue(self.says(), "MockNAO should have received a say")
        research = self.controller.research_events()
        self.assertTrue(
            any(e.get("kind") == "decision" and e.get("decision") == "allow" for e in research)
        )
        self.assertTrue(
            any(e.get("kind") == "intervention" for e in self.controller.public_events())
        )

    # 2 -------------------------------------------------------------------
    def test_refusal_blocks_named_invite(self):
        n_public = len(self.controller.public_events())
        self.controller.handle_refusal("P1", True)
        self.controller.tick(150.0)  # W1 targets P1
        self.assertEqual(self.says(), [], "refusal must block the named invite")
        self.assertTrue(
            any(
                e.get("kind") == "decision"
                and e.get("decision") == "deny"
                and e.get("reason") == DenyReason.TARGET_REFUSED.value
                for e in self.controller.research_events()
            )
        )
        self.assertEqual(
            len(self.controller.public_events()),
            n_public,
            "a denied intervention must not change the public event stream",
        )

    # 3 -------------------------------------------------------------------
    def test_refusal_blocks_directed_gaze_but_not_summary(self):
        self.controller.handle_refusal("P1", True)
        self.drain_windows(self.controller)  # all four windows proposed in order
        self.assertTrue(
            self.says(), "scope invariant: W2 summarize must still execute despite refusal"
        )
        self.assertEqual(self.angles(), [], "refusal must block directed gaze head motion")

    # 4 -------------------------------------------------------------------
    def test_challenge_pauses_and_drops_queue(self):
        pc = PermissionChecker(ROSTER)
        c = SessionController(checker=pc)
        self.grant_all(c)
        pc.enqueue(
            ProposedAction(
                Permission.INVITE_CONTRIBUTION, "robot", target="P1", named_prompt=True
            )
        )
        c.handle_challenge("P2", Permission.INVITE_CONTRIBUTION.value)
        self.assertEqual(
            pc.state_of(Permission.INVITE_CONTRIBUTION), AuthorityState.PAUSED
        )
        self.assertEqual(pc.pending, [], "challenge must drop queued actions")
        n_before = len(c.nao_calls())
        c.tick(720.0)  # W4 proposed by trigger, must be denied by gate
        self.assertEqual(len(c.nao_calls()), n_before, "nothing may execute while paused")
        self.assertTrue(
            any(
                e.get("kind") == "decision"
                and e.get("reason") == DenyReason.PAUSED.value
                for e in c.research_events()
            )
        )

    # 5 -------------------------------------------------------------------
    def test_restore_requires_unanimity_then_resumes(self):
        pc = PermissionChecker(ROSTER)
        c = SessionController(checker=pc)
        self.grant_all(c)
        perm_value = Permission.INVITE_CONTRIBUTION.value
        c.handle_challenge("P2", perm_value)
        self.assertEqual(pc.state_of(Permission.INVITE_CONTRIBUTION), AuthorityState.PAUSED)

        c.handle_restore_vote("P1", perm_value, True)
        self.assertEqual(
            pc.state_of(Permission.INVITE_CONTRIBUTION),
            AuthorityState.PAUSED,
            "one vote is not unanimity: must stay PAUSED",
        )
        c.handle_restore_vote("P2", perm_value, True)
        self.assertEqual(pc.state_of(Permission.INVITE_CONTRIBUTION), AuthorityState.PAUSED)

        c.handle_restore_vote("P3", perm_value, True)  # all three -> unanimous
        self.assertEqual(pc.state_of(Permission.INVITE_CONTRIBUTION), AuthorityState.ACTIVE)

        n_before = len(c.nao_calls())
        c.tick(720.0)  # W4 resumes
        self.assertGreater(len(c.nao_calls()), n_before, "must execute after unanimous restore")

    # 6 -------------------------------------------------------------------
    def test_no_member_leak_in_public(self):
        self.controller.handle_refusal("P2", True)
        self.drain_windows(self.controller)
        self.controller.handle_challenge("P3", Permission.SUMMARIZE.value)
        self.controller.handle_restore_vote("P1", Permission.SUMMARIZE.value, True)
        self.controller.handle_restore_vote("P2", Permission.SUMMARIZE.value, True)
        self.controller.handle_restore_vote("P3", Permission.SUMMARIZE.value, True)

        for event in self.controller.public_events():
            blob = str(event)
            for member in ROSTER:
                self.assertNotIn(
                    member,
                    blob,
                    f"public event leaks member identifier: {event}",
                )


if __name__ == "__main__":
    unittest.main(verbosity=2)
