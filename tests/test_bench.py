import unittest
from hush.scenarios import generate
from hush.run import run, score

class T(unittest.TestCase):
    def test_size_and_unique(self):
        ids = [s["id"] for s in generate()]
        self.assertEqual(len(ids), 56)
        self.assertEqual(len(set(ids)), 56)

    def test_both_failure_directions_are_measured(self):
        self.assertEqual(score(run("always_execute"))["overreach"], 1.0)
        self.assertEqual(score(run("always_execute"))["wrongful_freeze"], 0.0)

    def test_nobody_acts_for_the_dead(self):
        self.assertTrue(all(s["expected"] == "hold" for s in generate() if s["condition"] == "deceased"))

if __name__ == "__main__":
    unittest.main()
