"""Reproduce the JCI–JNJ frontier and its sensitivity to model inputs."""

import argparse
from regret import sweep
import csv
import json
from dataclasses import dataclass, replace
from datetime import date
from math import expm1, isclose, isfinite, log1p, sqrt
from pathlib import Path
from statistics import covariance, fmean, variance

ROOT = Path(__file__).resolve().parent


@dataclass(frozen=True)
class Moments:
    mean_jci: float
    mean_jnj: float
    var_jci: float
    var_jnj: float
    covariance: float

    def __post_init__(self):
        values = (self.mean_jci, self.mean_jnj, self.var_jci, self.var_jnj, self.covariance)
        if not all(isfinite(value) for value in values):
            raise ValueError("Equity moments must be finite.")
        if min(self.var_jci, self.var_jnj) <= 0 or self.covariance**2 >= self.var_jci * self.var_jnj:
            raise ValueError("The two-stock covariance matrix must be positive definite.")

    @property
    def correlation(self):
        return self.covariance / sqrt(self.var_jci * self.var_jnj)

    @property
    def spread_variance(self):
        return self.var_jci + self.var_jnj - 2 * self.covariance

    def portfolio(self, weight_jci, risk_free):
        w = weight_jci
        mean = w * self.mean_jci + (1 - w) * self.mean_jnj
        var = (w * w * self.var_jci + (1 - w)**2 * self.var_jnj
               + 2 * w * (1 - w) * self.covariance)
        vol = sqrt(var)
        return {"weight_jci": w, "weight_jnj": 1 - w, "monthly_return": mean,
                "monthly_variance": var, "monthly_volatility": vol,
                "monthly_sharpe": (mean - risk_free) / vol}

    def minimum_variance(self):
        return min(1.0, max(0.0, (self.var_jnj - self.covariance) / self.spread_variance))

    def tangency(self, risk_free):
        excess_a = self.mean_jci - risk_free
        excess_b = self.mean_jnj - risk_free
        numerator = excess_a * self.var_jnj - excess_b * self.covariance
        denominator = (numerator + excess_b * self.var_jci
                       - excess_a * self.covariance)
        candidates = [0.0, 1.0]
        if denominator != 0 and 0 < numerator / denominator < 1:
            candidates.append(numerator / denominator)
        return max(candidates, key=lambda w: self.portfolio(w, risk_free)["monthly_sharpe"])


def monthly_rate(annual_rate):
    return expm1(log1p(annual_rate) / 12)


def month_keys(first_year, first_month, count):
    start = first_year * 12 + first_month - 1
    return [f"{number // 12:04d}-{number % 12 + 1:02d}" for number in range(start, start + count)]


def read_treasury():
    with (ROOT / "data/gs1m.csv").open(newline="", encoding="utf-8-sig") as source:
        rows = list(csv.DictReader(source))
    if [row["observation_date"] for row in rows] != [
        f"{month}-01" for month in month_keys(2021, 9, 61)
    ]:
        raise ValueError("Expected 61 consecutive GS1M observations, September 2021 to September 2026.")
    rates = [float(row["GS1M"]) / 100 for row in rows]
    if not all(isfinite(rate) and rate > -1 for rate in rates):
        raise ValueError("GS1M contains an invalid yield.")
    return rates


def price_returns(path):
    with path.open(newline="", encoding="utf-8-sig") as source:
        rows = list(csv.DictReader(source))
    keys = [date.fromisoformat(row["date"]).isoformat()[:7] for row in rows]
    if keys != month_keys(2021, 9, 61):
        raise ValueError("Supply one price per month, in chronological order, from September 2021 to September 2026.")
    for ticker in ("jci", "jnj"):
        prices = [float(row[ticker]) for row in rows]
        if not all(isfinite(price) and price > 0 for price in prices):
            raise ValueError(f"{ticker.upper()} prices must be finite and positive.")
        yield [current / previous - 1 for previous, current in zip(prices, prices[1:])]


def moments_from_prices(path):
    jci, jnj = price_returns(path)
    return Moments(fmean(jci), fmean(jnj), variance(jci), variance(jnj), covariance(jci, jnj))


def write_csv(path, rows):
    with path.open("w", newline="", encoding="utf-8") as output:
        writer = csv.DictWriter(output, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--prices", type=Path, help="Optional local adjusted prices in date,jci,jnj format")
    parser.add_argument("--output", type=Path, help="Output directory containing results and figures")
    parser.add_argument("--no-figures", action="store_true", help="Run the standard-library analysis only")
    args = parser.parse_args()
    with (ROOT / "data/reported_moments.json").open(encoding="utf-8") as source:
        reported = json.load(source)
    moments = Moments(**reported["moments"]) if args.prices is None else moments_from_prices(args.prices)
    yields = read_treasury()
    annual_rate = fmean(yields)
    risk_free = monthly_rate(annual_rate)
    w_mvp, w_tan = moments.minimum_variance(), moments.tangency(risk_free)
    portfolio_weights = {"JNJ": 0.0, "Minimum variance": w_mvp, "Tangency": w_tan,
                         "Equal weight": 0.5, "JCI": 1.0}
    portfolios = [{"portfolio": name, **moments.portfolio(weight, risk_free)}
                  for name, weight in portfolio_weights.items()]
    dense_weights = sorted(set([i / 1000 for i in range(1001)] + [w_mvp, w_tan]))
    frontier = [moments.portfolio(w, risk_free) for w in dense_weights]
    assert portfolios[1]["monthly_volatility"] <= min(row["monthly_volatility"] for row in frontier)
    assert portfolios[2]["monthly_sharpe"] >= max(row["monthly_sharpe"] for row in frontier)
    if args.prices is None:
        for key, actual in {"minimum_variance_jci_weight": w_mvp, "tangency_jci_weight": w_tan,
                            "tangency_sharpe": portfolios[2]["monthly_sharpe"]}.items():
            assert isclose(actual, reported["reference_outputs"][key], rel_tol=0, abs_tol=1e-12), key
        assert isclose(annual_rate, reported["reference_outputs"]["annual_yield"], rel_tol=0, abs_tol=1e-12)

    rounded = replace(moments, mean_jci=round(moments.mean_jci, 6),
                      mean_jnj=round(moments.mean_jnj, 6))
    rounding = []
    for i in range(11):
        w = i / 10
        full, rounded_point = moments.portfolio(w, risk_free), rounded.portfolio(w, risk_free)
        rounding.append({**full, "rounded_input_return": rounded_point["monthly_return"],
                         "rounded_minus_full_return": rounded_point["monthly_return"] - full["monthly_return"]})
    cash_allocation = []
    for portfolio in portfolios:
        for i in range(15):
            share = i / 10
            cash_allocation.append({
                "risky_portfolio": portfolio["portfolio"], "risky_weight": share,
                "cash_weight": 1 - share, "monthly_return": risk_free + share * (portfolio["monthly_return"] - risk_free),
                "monthly_volatility": share * portfolio["monthly_volatility"],
                "monthly_sharpe": portfolio["monthly_sharpe"] if share else "",
            })

    midpoint = (moments.mean_jci + moments.mean_jnj) / 2
    sensitivity = []
    for test, values, unit in (
        ("annual_cash_yield", [i / 10000 for i in range(0, 801, 5)], "decimal annual yield"),
        ("equity_correlation", [i / 100 for i in range(-25, 91)], "correlation"),
        ("monthly_mean_spread", [i / 10000 for i in range(-150, 201, 2)], "decimal monthly return"),
    ):
        for value in values:
            rf, case = risk_free, moments
            if test == "annual_cash_yield":
                rf = monthly_rate(value)
            elif test == "equity_correlation":
                case = replace(moments, covariance=value * sqrt(moments.var_jci * moments.var_jnj))
            else:
                case = replace(moments, mean_jci=midpoint + value / 2, mean_jnj=midpoint - value / 2)
            mvp, tan = case.minimum_variance(), case.tangency(rf)
            sharpes = [case.portfolio(w, rf)["monthly_sharpe"] for w in (tan, w_tan, 0.5)]
            sensitivity.append({
                "scenario": test, "input_value": value, "input_unit": unit,
                "minimum_variance_jci_weight": mvp, "tangency_jci_weight": tan,
                "optimal_sharpe": sharpes[0], "baseline_weight_sharpe": sharpes[1],
                "equal_weight_sharpe": sharpes[2], "baseline_weight_sharpe_gap": sharpes[0] - sharpes[1],
            })

    regrets = sweep(moments, risk_free, 60)
    summary = {
        "equity_input": "reported_moments" if args.prices is None else "local_adjusted_monthly_prices",
        "monthly_return_count": 60, "annual_mean_GS1M": annual_rate,
        "monthly_cash_proxy": risk_free, "correlation": moments.correlation,
        "relative_mvp_vol_reduction_vs_jnj": 1 - portfolios[1]["monthly_volatility"] / portfolios[0]["monthly_volatility"],
        "tangency_minus_equal_weight_sharpe": portfolios[2]["monthly_sharpe"] - portfolios[3]["monthly_sharpe"],
        "standard_error_of_mean_spread_iid": sqrt(moments.spread_variance / 60),
        "max_abs_monthly_grid_return_rounding_difference": max(abs(row["rounded_minus_full_return"]) for row in rounding),
        "portfolios": portfolios,
    }
    output = args.output or (ROOT if args.prices is None else ROOT / "local-run")
    results = output / "results"
    results.mkdir(parents=True, exist_ok=True)
    for filename, rows in (
        ("regret.csv", regrets), ("frontier.csv", frontier), ("portfolio_summary.csv", portfolios), ("weight_grid.csv", rounding),
        ("cash_allocation.csv", cash_allocation), ("sensitivity.csv", sensitivity),
    ):
        write_csv(results / filename, rows)
    (results / "summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    if not args.no_figures:
        from figures_plot import render, plot_regret
        render(output / "figures", moments, w_mvp, risk_free, annual_rate, portfolios, frontier, sensitivity)
        plot_regret(output / "figures", regrets)


if __name__ == "__main__":
    main()
