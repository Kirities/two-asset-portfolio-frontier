"""Risk budgets and Sharpe indifference sets for the archived two-stock study."""
from math import sqrt

import json
from statistics import fmean
from regret import solve
from analyze import ROOT, Moments, monthly_rate, read_treasury, write_csv


def band(m, cash, tolerance):
    """Invert a positive Sharpe floor with positive excess returns on [0,1]."""
    spread = m.mean_jci - m.mean_jnj
    excess = m.mean_jnj - cash
    peak = m.portfolio(m.tangency(cash), cash)["monthly_sharpe"]
    if not (0 < tolerance < peak and min(excess, excess + spread) > 0):
        raise ValueError("Expected a positive floor below the peak and positive premia.")
    k = (peak - tolerance)**2
    a = k * m.spread_variance - spread**2
    b = 2 * (k * (m.covariance - m.var_jnj) - excess * spread)
    c = k * m.var_jnj - excess**2
    if a <= 0:
        raise ValueError("This study uses the bounded quadratic case.")
    delta = sqrt(b*b - 4*a*c)
    return dict(loss=tolerance, floor=peak-tolerance, lower=max(0., (-b-delta)/(2*a)),
                upper=min(1., (-b+delta)/(2*a)))


def budgets(m, cash):
    target = m.portfolio(m.minimum_variance(), cash)["monthly_volatility"]
    for w in [0., m.minimum_variance(), .3, m.tangency(cash), .4, .5, 1.]:
        p = m.portfolio(w, cash)
        vol = p["monthly_volatility"]
        share = w * (w*m.var_jci + (1-w)*m.covariance) / vol**2
        risky = target / vol
        yield dict(weight=w, jci_risk_share=share, jci=risky*w, jnj=risky*(1-w),
                   cash=1-risky, mean=cash+target*p["monthly_sharpe"],
                   target_volatility=target)


def implied(m, cash):
    """Invert the interior first order condition at a fixed midpoint."""
    premium = (m.mean_jci + m.mean_jnj) / 2 - cash
    robust = next(solve(m, cash, sqrt(m.spread_variance / 60)))["weight_jci"]
    for w in [0., m.minimum_variance(), .3, m.tangency(cash), robust, .4, .5, 1.]:
        v = m.portfolio(w, cash)["monthly_variance"]
        slope = m.spread_variance * (w - m.minimum_variance())
        yield dict(weight=w, implied_bp=10000 * premium * slope / (v - (w-.5)*slope))


def inputs():
    data = json.loads((ROOT/"data/reported_moments.json").read_text(encoding="utf8"))
    return Moments(**data["moments"]), monthly_rate(fmean(read_treasury()))


if __name__ == "__main__":
    m, rf = inputs()
    write_csv(ROOT/"results/implied.csv", list(implied(m, rf)))
    write_csv(ROOT/"results/bands.csv", [band(m, rf, t) for t in (.0001, .001, .005, .01)])
    write_csv(ROOT/"results/budgets.csv", list(budgets(m, rf)))
