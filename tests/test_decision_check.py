import unittest
from tools.decision_check import throughput


class Capacity(unittest.TestCase):
    def test_shift(self):
        self.assertEqual(throughput({"A": 30, "B": 40}, 80), (30, ["A"]))
        self.assertEqual(throughput({"A": 60, "B": 40}, 80), (40, ["B"]))
        self.assertEqual(throughput({"A": 40, "B": 40}, 20), (20, ["A", "B"]))
        self.assertEqual(throughput({"A": 0, "B": 40}, 80), (0, ["A"]))
        for bad in [None, "", False, -1]:
            with self.assertRaises(ValueError):
                throughput({"A": bad, "B": 40}, 80)
