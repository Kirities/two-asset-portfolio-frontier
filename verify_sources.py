"""Audit local vendor exports. Write aggregates only, leaving baseline files intact."""
import argparse
import csv
import json
from collections import defaultdict
from datetime import datetime, timezone
from math import sqrt
from pathlib import Path
from statistics import covariance, fmean, variance

from analyze import ROOT, Moments, monthly_rate, month_keys, read_treasury, write_csv
from regret import solve

MONTHS = month_keys(2021, 9, 61)


def check_h15(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        rows = csv.reader(stream)
        header = next(row for row in rows if row[0] == "Time Period")
        col = header.index("RIFLGFCM01_N.B")
        days = defaultdict(dict)
        for row in rows:
            day, value = row[0], row[col]
            if day[:7] in MONTHS and value not in ("", "ND"):
                group = days[day[:7]]
                if day in group:
                    raise ValueError(f"Duplicate observation: {day}")
                group[day] = float(value)
    for month, published in zip(MONTHS, read_treasury(), strict=True):
        values = days[month].values()
        if len(values) < 15 or abs(round(fmean(values), 2) - 100 * published) > 1e-8:
            raise ValueError(f"Check H.15 coverage or revised yield: {month}")
    return sum(map(len, days.values()))


def returns(path, ticker):
    record = json.loads(path.read_bytes())["chart"]["result"][0]
    meta = record["meta"]
    if meta["symbol"] != ticker or meta["currency"] != "USD" or meta["dataGranularity"] != "1d":
        raise ValueError(f"Expected daily USD prices for {ticker}")
    prices = {}
    last = 0
    for ts, price in zip(record["timestamp"], record["indicators"]["adjclose"][0]["adjclose"], strict=True):
        if ts <= last or price is None or not price > 0:
            raise ValueError(f"Invalid observation for {ticker}")
        last = ts
        month = datetime.fromtimestamp(ts, timezone.utc).strftime("%Y-%m")
        if month in MONTHS:
            prices[month] = price
    if list(prices) != MONTHS:
        raise ValueError(f"Missing months for {ticker}")
    values = list(prices.values())
    return [b / a - 1 for a, b in zip(values, values[1:])]


def metrics(m):
    cash = monthly_rate(fmean(read_treasury()))
    w = m.tangency(cash)
    robust = next(solve(m, cash, sqrt(m.spread_variance / 60)))
    return dict(**vars(m), correlation=m.correlation, minimum_variance_jci=m.minimum_variance(),
                tangency_jci=w, sharpe=m.portfolio(w, cash)["monthly_sharpe"],
                minimax_jci=robust["weight_jci"])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for key in ("h15", "jci", "jnj", "output"):
        parser.add_argument("--" + key, required=True, type=Path)
    args = parser.parse_args()
    n = check_h15(args.h15)
    a, b = returns(args.jci, "JCI"), returns(args.jnj, "JNJ")
    archived = json.loads((ROOT / "data/reported_moments.json").read_bytes())
    base = metrics(Moments(**archived["moments"]))
    updated = metrics(Moments(fmean(a), fmean(b), variance(a), variance(b), covariance(a, b)))
    write_csv(args.output, [dict(metric=k, reported_basis=v, month_end_basis=updated[k],
                                 difference=updated[k]-v) for k, v in base.items()])
    print(f"{n} H.15 observations, 61 matched months, 60 paired returns")


if __name__ == "__main__":
    main()
