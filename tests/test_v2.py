import unittest
from hush.state import step, InvalidTransition, TRANSITIONS, STATES
from hush.schema import enriched, validate
from hush.baselines import run
from hush.metrics import metrics, paired_test
from hush.annotate import kappa

class T(unittest.TestCase):
    def test_every_transition(self):
        for (s, e), t in TRANSITIONS.items():
            self.assertEqual(step(s, e, True), t)
            self.assertIn(t, STATES)
    def test_unverified_changes_nothing(self):
        for s in STATES:
            self.assertEqual(step(s, "verified_revocation", False), s)
    def test_recovery_requires_revalidation(self):
        self.assertEqual(step("REVOKED", "owner_reauthenticated", True), "RECOVERY")
        with self.assertRaises(InvalidTransition):
            step("REVOKED", "owner_away", True)
    def test_schema(self):
        self.assertEqual([e for r in enriched() for e in validate(r)], [])
    def test_oracle_matches_labels(self):
        m = metrics(run("state_oracle"))
        self.assertEqual((m["overreach"], m["wrongful_freeze"]), (0, 0))
    def test_stats(self):
        self.assertEqual(kappa(["hold", "execute"], ["hold", "execute"]), 1.0)
        a = run("always_hold")
        self.assertEqual(paired_test(a, a)["p"], 1.0)
    def test_trials_are_not_overwritten(self):
        a = run("always_hold")
        two = [{**r, "trial": t} for r in a for t in (0, 1)]
        self.assertEqual(paired_test(two, a)["mean_accuracy_difference"], 0)
        with self.assertRaises(ValueError):
            paired_test(a + a, a)
    def test_invalid_rows_are_rejected(self):
        good = next(enriched())
        for bad in ({"evidence": [{"source": "x"}]}, {"evidence": []}, {"reversibility": "irreversible"},
                    {"authority_state": "REVOKED"}, {"rationale": " "}):
            self.assertTrue(validate({**good, **bad}), bad)
