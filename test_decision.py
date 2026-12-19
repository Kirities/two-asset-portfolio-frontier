import unittest
from decision import inputs, budgets, band


class DecisionTests(unittest.TestCase):
    def test_membership(self):
        m, rf = inputs()
        for t in (.0001, .001, .005, .01):
            row = band(m, rf, t)
            for j in range(10001):
                w = j / 10000
                self.assertEqual(row["lower"] <= w <= row["upper"],
                                 m.portfolio(w, rf)["monthly_sharpe"] >= row["floor"])

    def test_assets(self):
        m, rf = inputs()
        for r in budgets(m, rf):
            x, y, z = r["jci"], r["jnj"], r["cash"]
            self.assertAlmostEqual(x+y+z, 1)
            self.assertGreaterEqual(z, 0)
            self.assertAlmostEqual(x*m.mean_jci+y*m.mean_jnj+z*rf, r["mean"])
            self.assertAlmostEqual(x*x*m.var_jci+y*y*m.var_jnj+2*x*y*m.covariance,
                                   r["target_volatility"]**2)
            self.assertAlmostEqual((y*y*m.var_jnj+x*y*m.covariance)/r["target_volatility"]**2,
                                   1-r["jci_risk_share"])

    def test_inverse(self):
        from decision import implied
        from dataclasses import replace
        m, rf = inputs()
        midpoint = (m.mean_jci + m.mean_jnj)/2
        for r in implied(m, rf):
            half = r["implied_bp"]/20000
            scenario = replace(m, mean_jci=midpoint+half, mean_jnj=midpoint-half)
            self.assertAlmostEqual(scenario.tangency(rf), r["weight"])
