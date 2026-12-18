import json
import unittest
from dataclasses import replace
from statistics import fmean

from analyze import ROOT, Moments, monthly_rate, read_treasury
from regret import endpoints, solve, sweep


class AllocationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.m = Moments(**json.loads((ROOT / "data/reported_moments.json").read_text())["moments"])
        cls.rf = monthly_rate(fmean(read_treasury()))

    def test_zero_radius(self):
        best = next(solve(self.m, self.rf, 0))
        self.assertEqual(best["weight_jci"], self.m.tangency(self.rf))
        self.assertEqual(best["worst_regret"], 0)

    def test_invalid_inputs(self):
        with self.assertRaises(ValueError):
            endpoints(self.m, -1)
        with self.assertRaises(ValueError):
            replace(self.m, covariance=1)

    def test_symmetric_pair(self):
        m = Moments(.01, .01, .004, .004, .001)
        self.assertAlmostEqual(next(solve(m, .002, .008))["weight_jci"], .5)

    def test_grid_and_interior(self):
        for cash in (self.rf, .03):
            for radius in (.001, .012, .025):
                best = next(solve(self.m, cash, radius))
                cases = endpoints(self.m, radius)
                peaks = [c.portfolio(c.tangency(cash), cash)["monthly_sharpe"] for c in cases]
                grid = min(max(s - c.portfolio(k / 2000, cash)["monthly_sharpe"]
                               for s, c in zip(peaks, cases)) for k in range(2001))
                self.assertLessEqual(best["worst_regret"], grid + 1e-12)
                self.assertLess(grid - best["worst_regret"], .0002)
                for j in range(21):
                    for c in endpoints(self.m, radius * j / 20):
                        peak = c.portfolio(c.tangency(cash), cash)["monthly_sharpe"]
                        actual = c.portfolio(best["weight_jci"], cash)["monthly_sharpe"]
                        self.assertLessEqual(peak - actual, best["worst_regret"] + 1e-12)

    def test_one_standard_error(self):
        rows = [r for r in sweep(self.m, self.rf, 60) if r["radius_se"] == 1]
        self.assertAlmostEqual(rows[0]["weight_jci"], .39512124)
        self.assertAlmostEqual(rows[0]["low_regret"], rows[0]["high_regret"])
        self.assertLess(rows[0]["worst_regret"], min(r["worst_regret"] for r in rows[1:]))

    def test_negative_covariance_two_crossings(self):
        # Both endpoint differences have the same sign despite interior roots.
        m = Moments(-.03, .01, .01, .001, -.003)
        best = next(solve(m, 0., .001))
        self.assertLess(best["worst_regret"], .00085)
        self.assertAlmostEqual(best["low_regret"], best["high_regret"])
