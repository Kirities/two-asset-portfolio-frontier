# Diversification and Weight Sensitivity in a Two-Stock Portfolio

[简体中文](README.zh-CN.md) · [Research report](docs/report.md)

A quantitative case study of Johnson Controls International (JCI) and Johnson & Johnson (JNJ) over 60 monthly returns. The analysis reconstructs the long-only mean–variance frontier, identifies the best cash allocation line for the two-stock universe, and measures how sensitive the optimal weights are to the cash yield, equity correlation, and expected-return spread.

| Portfolio | JCI weight | Mean monthly return | Monthly volatility | Monthly Sharpe |
|---|---:|---:|---:|---:|
| JNJ | 0.00% | 1.1880% | 5.1058% | 0.1722 |
| Minimum variance | 16.26% | 1.2928% | 4.9094% | 0.2004 |
| Maximum Sharpe | 37.47% | 1.4296% | 5.2397% | 0.2139 |
| Equal weight | 50.00% | 1.5104% | 5.7078% | 0.2105 |
| JCI | 100.00% | 1.8328% | 8.7355% | 0.1745 |

The minimum-variance allocation lowers volatility by **3.85% relative to JNJ** and raises the estimated mean by 10.48 basis points per month. The tangency allocation beats equal weight by **0.0034 monthly Sharpe units**. Its equity weight is particularly sensitive to the estimated return spread.

![Long-only JCI–JNJ frontier with the cash proxy, minimum-variance point, tangency point, and borrowing extension](figures/frontier.png)

## Reproduce the study

```sh
python -m pip install -r requirements.txt
python analyze.py
```

Use `python analyze.py --no-figures` to regenerate the tables using the Python standard library. The baseline uses [reported equity moments](data/reported_moments.json) and the [61 monthly GS1M observations](data/gs1m.csv). The [research report](docs/report.md) describes the data boundary and how to supply a local adjusted-price file.

- [Portfolio statistics](results/portfolio_summary.csv) and [summary metrics](results/summary.json)
- [Efficient-frontier coordinates](results/frontier.csv) and [cash allocations](results/cash_allocation.csv)
- [Sensitivity figure](figures/sensitivity.png) and [scenario grid](results/sensitivity.csv)
- [Ten-percentage-point grid and rounding check](results/weight_grid.csv)
