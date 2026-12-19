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

## Reproduce the study

```sh
python -m pip install -r requirements.txt
python analyze.py
python -m unittest -v
```

Use `python analyze.py --no-figures` to regenerate the tables using the Python standard library. The baseline uses [reported equity moments](data/reported_moments.json) and the [61 monthly GS1M observations](data/gs1m.csv). The [research report](docs/report.md) describes the data boundary and how to supply a local adjusted-price file.

- [Portfolio statistics](results/portfolio_summary.csv) and [summary metrics](results/summary.json)
- [Efficient-frontier coordinates](results/frontier.csv) and [cash allocations](results/cash_allocation.csv)
- [Sensitivity figure](figures/sensitivity.png) and [scenario grid](results/sensitivity.csv)
- [Ten-percentage-point grid and rounding check](results/weight_grid.csv)
- [Source comparison](results/source-comparison.csv) · [Reconstruction code](verify_sources.py) · [Data and literature](docs/report.md)

To refresh the overview chart after rebuilding the tables, run `python tools/render_overview.py`.
