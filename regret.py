"""Minimax Sharpe regret for a bounded error in the monthly mean spread."""
from dataclasses import replace
from math import isfinite, sqrt


def endpoints(moments, radius):
    if not isfinite(radius) or radius < 0:
        raise ValueError("The spread radius must be finite and nonnegative.")
    return tuple(replace(moments, mean_jci=moments.mean_jci + sign * radius / 2,
                         mean_jnj=moments.mean_jnj - sign * radius / 2)
                 for sign in (-1, 1))


def solve(moments, cash, radius):
    """Return the optimal fixed mix and an audit of each competing strategy.

    For each fixed weight Sharpe is affine in the spread. The oracle envelope
    is convex, so worst regret occurs at an endpoint. The two endpoint losses
    can cross twice. Between crossings the active loss is minimized at the
    corresponding tangency point, the crossing, or a long-only boundary.
    """
    cases = endpoints(moments, radius)
    optima = tuple(case.tangency(cash) for case in cases)
    maxima = tuple(c.portfolio(w, cash)["monthly_sharpe"] for c, w in zip(cases, optima))

    def losses(w):
        return tuple(s - c.portfolio(w, cash)["monthly_sharpe"]
                     for c, s in zip(cases, maxima))

    def difference(w):
        low, high = losses(w)
        return low - high

    base = moments.tangency(cash)
    candidates = [base, *optima, 0., 1.]
    # The derivative of (w - 1/2) / sigma has the sign of a linear
    # interpolation between these two endpoint values.
    d0 = moments.var_jnj + moments.covariance
    d1 = moments.var_jci + moments.covariance
    knots = [0., 1.]
    if d0 * d1 < 0:
        knots.insert(1, d0 / (d0 - d1))
        candidates.append(knots[1])
    for left, right in zip(knots, knots[1:]):
        start, end = difference(left), difference(right)
        if start * end >= 0:
            continue
        for _ in range(60):
            mid = (left + right) / 2
            if (difference(mid) < 0) == (start < 0):
                left = mid
            else:
                right = mid
        candidates.append((left + right) / 2)
    robust = min(candidates, key=lambda w: max(losses(w)))
    for label, weight in (("Minimax", robust), ("Baseline", base), ("Equal", .5),
                          ("Minimum variance", moments.minimum_variance())):
        low, high = losses(weight)
        yield dict(strategy=label, radius_bp=radius * 10000, weight_jci=weight,
                   low_optimum=optima[0], high_optimum=optima[1],
                   baseline_sharpe=moments.portfolio(weight, cash)["monthly_sharpe"],
                   low_regret=low, high_regret=high, worst_regret=max(low, high))


def sweep(moments, cash, count):
    scale = sqrt(moments.spread_variance / count)
    return [dict(radius_se=k / 40, **row) for k in range(81)
            for row in solve(moments, cash, scale * k / 40)]
