"""Regression tests for the authority gate. No simulator needed.

Run: python -m unittest discover -s tests -v
"""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from permission_checker import (
    Decision,
    DenyReason,
    AuthorityState,
    Permission,
    PermissionChecker,
    ProposedAction,
)


class TestGrantRules(unittest.TestCase):
    def setUp(self):
        self.pc = PermissionChecker(["A", "B", "C"], clock=lambda: 0.0)
        self.act = ProposedAction(Permission.INVITE_CONTRIBUTION, "robot")

    def test_unanimous_grant_required(self):
        self.assertFalse(self.pc.grant(Permission.INVITE_CONTRIBUTION, ["A", "B"]))
        self.assertEqual(
            self.pc.state_of(Permission.INVITE_CONTRIBUTION),
            AuthorityState.NEVER_GRANTED,
        )
        self.assertEqual(self.pc.decide(self.act).decision, Decision.DENY)

    def test_unanimous_grant_activates(self):
        self.assertTrue(self.pc.grant(Permission.INVITE_CONTRIBUTION, ["A", "B", "C"]))
        self.assertEqual(self.pc.decide(self.act).decision, Decision.ALLOW)

    def test_unknown_approver_rejected(self):
        with self.assertRaises(ValueError):
            self.pc.grant(Permission.INVITE_CONTRIBUTION, ["A", "B", "C", "X"])


class TestChallengeAndRevocation(unittest.TestCase):
    def setUp(self):
        self.pc = PermissionChecker(["A", "B", "C"], clock=lambda: 0.0)
        self.permission = Permission.CHANGE_TOPIC
        self.pc.grant(self.permission, ["A", "B", "C"])
        self.act = ProposedAction(self.permission, "robot")

    def test_challenge_pauses_and_clears_queue(self):
        self.pc.enqueue(self.act)
        self.assertTrue(self.pc.challenge(self.permission, "B"))
        self.assertEqual(self.pc.state_of(self.permission), AuthorityState.PAUSED)
        self.assertEqual(self.pc.decide(self.act).reason, DenyReason.PAUSED)
        self.assertEqual(self.pc.pending, [])

    def test_any_member_can_revoke(self):
        self.assertTrue(self.pc.revoke(self.permission, "C"))
        self.assertEqual(self.pc.state_of(self.permission), AuthorityState.REVOKED)
        v = self.pc.decide(self.act)
        self.assertEqual(v.reason, DenyReason.REVOKED)

    def test_revocation_stops_current_action(self):
        self.pc.dispatch(self.act)
        self.assertIsNotNone(self.pc.current)
        self.pc.revoke(self.permission, "A")
        self.assertIsNone(self.pc.current)
        self.assertEqual(self.pc.pending, [])

    def test_no_auto_resume(self):
        self.pc.revoke(self.permission, "A")
        self.assertFalse(self.pc.grant(self.permission, ["A", "B", "C"]))
        self.assertEqual(self.pc.state_of(self.permission), AuthorityState.REVOKED)

    def test_restore_requires_unanimous_agreement(self):
        self.pc.revoke(self.permission, "A")
        self.assertFalse(self.pc.restore(self.permission, ["A", "B"]))
        self.assertTrue(self.pc.restore(self.permission, ["A", "B", "C"]))
        self.assertEqual(self.pc.decide(self.act).decision, Decision.ALLOW)


class TestIndividualRefusalOverride(unittest.TestCase):
    def setUp(self):
        self.pc = PermissionChecker(["A", "B", "C"], clock=lambda: 0.0)
        self.permission = Permission.SUMMARIZE
        self.pc.grant(self.permission, ["A", "B", "C"])

    def test_refusal_overrides_collective_grant(self):
        self.pc.record_refusal("B")
        act = ProposedAction(self.permission, "robot", directed_gaze=True)
        v = self.pc.decide(act)
        self.assertEqual(v.decision, Decision.DENY)
        self.assertEqual(v.reason, DenyReason.INDIVIDUAL_REFUSAL)

    def test_general_action_allowed_despite_refusal(self):
        self.pc.record_refusal("B")
        act = ProposedAction(self.permission, "robot")
        self.assertEqual(self.pc.decide(act).decision, Decision.ALLOW)

    def test_named_prompt_to_refusing_member_blocked(self):
        self.pc.record_refusal("C")
        act = ProposedAction(
            self.permission, "robot", target="C", named_prompt=True
        )
        v = self.pc.decide(act)
        self.assertEqual(v.decision, Decision.DENY)
        self.assertEqual(v.reason, DenyReason.TARGET_REFUSED)

    def test_directed_gaze_blocked_when_anyone_refuses(self):
        self.pc.record_refusal("A")
        act = ProposedAction(self.permission, "robot", directed_gaze=True)
        v = self.pc.decide(act)
        self.assertEqual(v.decision, Decision.DENY)
        self.assertEqual(v.reason, DenyReason.INDIVIDUAL_REFUSAL)

    def test_clear_refusal_restores_allow(self):
        self.pc.record_refusal("B")
        self.pc.clear_refusal("B")
        act = ProposedAction(self.permission, "robot")
        self.assertEqual(self.pc.decide(act).decision, Decision.ALLOW)


class TestPrivacyAndLogging(unittest.TestCase):
    def setUp(self):
        self.pc = PermissionChecker(["A", "B", "C"], clock=lambda: 1.0)
        self.permission = Permission.INTERRUPT
        self.pc.grant(self.permission, ["A", "B", "C"])

    def test_refusal_not_in_public_events(self):
        self.pc.record_refusal("B")
        public = self.pc.public_events()
        self.assertFalse(any(e.get("member") == "B" for e in public))
        research = self.pc.research_events()
        self.assertTrue(any(e.get("kind") == "refusal" for e in research))

    def test_written_contribution_unattributed_publicly(self):
        self.pc.submit_written_contribution("C", "We should consider X")
        public_texts = [e.get("text") for e in self.pc.public_events()]
        self.assertIn("We should consider X", public_texts)
        for e in self.pc.public_events():
            self.assertNotIn("member", e)

    def test_objection_requires_participant_approval(self):
        self.pc.add_objection("A", "I disagree")
        self.assertEqual(self.pc.final_record_objections(), [])
        self.assertTrue(self.pc.approve_objection("A", "I disagree"))
        self.assertEqual(self.pc.final_record_objections()[0]["text"], "I disagree")

    def test_log_is_deterministic(self):
        def build():
            pc = PermissionChecker(["A", "B"], clock=lambda: 0.0)
            pc.grant(Permission.SUMMARIZE, ["A", "B"])
            pc.record_refusal("A")
            pc.decide(ProposedAction(Permission.SUMMARIZE, "robot"))
            return pc.research_events()

        self.assertEqual(build(), build())


if __name__ == "__main__":
    unittest.main(verbosity=2)
