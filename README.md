# Diversification and Weight Sensitivity in a Two-Stock Portfolio

*Mean–variance optimization, Sharpe ratio sensitivity and minimax regret for JCI and JNJ*

[简体中文](README.zh-CN.md) · [Research report](docs/report.md) · [Python analysis](analyze.py)

The allocation decision depends on what the investor wants to protect. Minimum variance limits volatility, maximum Sharpe rewards excess return per unit of risk, and minimax regret limits the cost of getting expected returns wrong. This study compares all three objectives with a 50/50 allocation using 60 monthly returns.

![At one standard error of uncertainty the minimax allocation holds 39.51% in JCI](overview.svg)

[Figure data](results/regret.csv) · [Figure code](tools/render_overview.py)

## Portfolio weights and risk-adjusted returns

Moving **12.53 percentage points** of a 50/50 portfolio from Johnson Controls International (JCI) to Johnson & Johnson (JNJ) raises the monthly Sharpe ratio by just **0.0034**, from 0.2105 to 0.2139. The Sharpe-maximising portfolio holds 37.47% in JCI, more than twice the minimum-variance weight of 16.26%. Both long-only solutions use summary statistics for 60 monthly returns.

| Portfolio | JCI weight | Mean monthly return | Monthly volatility | Monthly Sharpe |
|---|---:|---:|---:|---:|
| JNJ | 0.00% | 1.1880% | 5.1058% | 0.1722 |
| Minimum variance | 16.26% | 1.2928% | 4.9094% | 0.2004 |
| Maximum Sharpe | 37.47% | 1.4296% | 5.2397% | 0.2139 |
| Equal weight | 50.00% | 1.5104% | 5.7078% | 0.2105 |
| JCI | 100.00% | 1.8328% | 8.7355% | 0.1745 |

Compared with JNJ alone, the minimum-variance portfolio reduces monthly volatility by **3.85%** and increases mean monthly return by 10.48 basis points. When the two stocks have the same assumed expected return at the baseline midpoint, this portfolio also maximizes the Sharpe ratio.

![Long-only JCI–JNJ frontier with the cash proxy, minimum-variance point, tangency point, and borrowing extension](figures/frontier.png)

### A fixed allocation under return uncertainty

Allow the monthly return spread to move by one standard error in either direction. A **39.51% JCI** allocation cuts worst-case Sharpe regret by **8.83%** relative to the baseline optimum. [Model](regret.py) · [Scenario results](results/regret.csv) · [Figure](figures/regret.png)

## Weight precision and acceptable performance loss

A portfolio manager may have a tolerance for a small reduction in the Sharpe ratio while facing practical limits on the number of trades. The [weight intervals](results/bands.csv) turn that tolerance into a range of holdings. With the return and covariance estimates fixed, a permissible monthly Sharpe loss of 0.001 allows JCI weights from **31.41% to 44.00%**. Tightening the tolerance to 0.0001 narrows the range to 35.51% through 39.48%. At a tolerance of 0.005, the interval stretches from 24.29% to 53.02% and includes equal weighting.

The endpoints answer a concrete question about a position already held. A portfolio starting at 50% JCI would need to move about six percentage points toward JNJ to enter the 0.001 interval. Moving all the way to the estimated optimum would require more than twice that change. At the looser 0.005 tolerance, the initial position already qualifies. Choosing a tolerance therefore affects whether a trade is indicated at all. Determining whether the improvement pays for the trade would also require execution costs and an intended holding period.

The intervals describe the shape of the objective under one set of estimates. The minimax calculation changes those estimates by shifting the expected return spread in both directions while preserving the midpoint. For each spread, regret measures the difference between the best Sharpe attainable with knowledge of that spread and the Sharpe earned by a single fixed allocation. A weight of 39.51% in JCI gives up about 0.00010 of monthly Sharpe at the baseline. Its proximity to the upper end of the tightest interval shows how little baseline performance needs to change to reduce the largest shortfall across those scenarios.

## Equal dollars and equal risk

Holding half the money in each stock assigns about **69.28% of portfolio volatility to JCI**. The calculation scales each position's marginal effect on volatility by its weight. JCI has the higher standalone volatility, so it can account for half the combined risk with substantially less than half the capital. At the maximum-Sharpe weight, JCI contributes 50.96% of volatility. At the minimum-variance weight its contribution falls to 16.26%, equal to its share of capital because the two stocks have equal marginal effects on volatility at the interior minimum.

The near balance of risk at the Sharpe optimum has a specific explanation. The two stocks have similar individual Sharpe ratios, 0.1745 for JCI and 0.1722 for JNJ. At exactly equal positive individual Sharpe ratios, weighting each stock in inverse proportion to its standalone volatility both equalizes their risk contributions and maximizes the pair's Sharpe ratio for a nonsingular covariance matrix. Changing expected returns can break that coincidence while leaving the risk split at any fixed weight unchanged.

## Comparing portfolios at the same monthly volatility

The [risk budget calculations](results/budgets.csv) scale each stock mix to the 4.9094% monthly volatility of the minimum-variance portfolio. Cash earns the baseline proxy rate and has zero volatility in this comparison. Scaling both stock positions down in the same proportion preserves their relative weights. The remaining capital goes to cash. Since the target is the lowest volatility attainable with stocks alone, none of these comparisons needs borrowing.

For the Sharpe-maximizing mix, the full portfolio holds 35.11% JCI, 58.58% JNJ and 6.30% cash. Its mean monthly return at the common risk budget is 1.3590%. The equal stock mix requires nearly 14% cash to reach the same risk level and delivers 1.3423%. The difference is about **1.67 basis points per month**. Looking only at the fully invested means would put the equal mix ahead because it accepts more volatility.

A simpler 40% JCI and 60% JNJ stock mix needs 7.71% cash and yields a mean of 1.3582% after scaling. Its gap from the best scaled portfolio is less than a tenth of a basis point per month. This comparison puts the curvature of the Sharpe objective into return units and separates the choice of stocks from the amount of total exposure. The [calculation script](decision.py) produces both the weight intervals and the common-risk comparison.

### Equity weights and account weights after adding cash

A distinction between two denominators matters when placing an order. A 40% JCI weight in the stock portfolio means 40% of the capital left after setting aside cash. With 7.71% held in cash, the resulting JCI position represents about 36.91% of total wealth and JNJ represents 55.37%. Quoting the original 40% against total wealth while also keeping the cash reserve would raise JCI's share of the risky holdings and change the risk budget.

This distinction also explains why the table of scaled portfolios retains the original JCI risk contribution. Multiplying both positions by the same positive fraction scales portfolio volatility and each asset's contribution by that fraction. Their ratio stays unchanged. In the 40% stock mix, JCI continues to account for 54.99% of volatility after adding cash. Cash changes the amount of risk taken, while the split between the two stocks determines how that risk is distributed.

## Return expectations implied by the stock mix

An alternative reading of the same holdings starts with the proposed trade. Holding the average return of the two stocks fixed, a move from the optimal mix to 40% JCI would be consistent with raising JCI's expected advantage from 64.49 to 70.64 basis points per month. A move to equal weights would require 92.65 basis points to be optimal under the same model. This [inverse calculation](results/implied.csv) gives the investment committee a return assumption to examine alongside each proposed weight.

The one-standard-error minimax portfolio has a different motivation. It accepts a small deterioration at the central estimate to reduce the largest loss across alternative spreads. Its implied advantage of 69.47 basis points shows how two investors can hold the same position for different reasons. One may expect a larger return spread. The other may keep the original forecast and attach more importance to the cost of being wrong.

## Reproduce the study

```sh
python -m pip install -r requirements.txt
python analyze.py
python decision.py
python -m unittest -v
```

Use `python analyze.py --no-figures` to regenerate the tables using the Python standard library. The baseline uses [reported equity moments](data/reported_moments.json) and the [61 monthly GS1M observations](data/gs1m.csv). The [research report](docs/report.md) describes the data boundary and how to supply a local adjusted-price file.

- [Portfolio statistics](results/portfolio_summary.csv) and [summary metrics](results/summary.json)
- [Efficient-frontier coordinates](results/frontier.csv) and [cash allocations](results/cash_allocation.csv)
- [Sensitivity figure](figures/sensitivity.png) and [scenario grid](results/sensitivity.csv)
- [Ten-percentage-point grid and rounding check](results/weight_grid.csv)
- [Source comparison](results/source-comparison.csv) · [Reconstruction code](verify_sources.py) · [Data and literature](docs/report.md)

To refresh the overview chart after rebuilding the tables, run `python tools/render_overview.py`.
