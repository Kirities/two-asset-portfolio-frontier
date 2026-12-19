# Diversification and Weight Sensitivity in a Two-Stock Portfolio

*Mean–variance optimization, Sharpe ratio sensitivity and minimax regret for JCI and JNJ*

[简体中文](report.zh-CN.md) · [Project overview](../README.md)

**Keywords**  Efficient frontier · Sharpe ratio · Minimax regret

## Abstract

For Johnson Controls International and Johnson & Johnson, the maximum-Sharpe portfolio gains only 0.0034 in monthly Sharpe over equal weighting. Yet the cost of missing the optimal weight depends sharply on the direction of the return error. A minimax analysis based on 60 monthly returns places 39.51% in JCI when the spread may vary by one standard error. This reduces the largest Sharpe shortfall by 8.83% relative to the baseline optimum, at a cost of 0.00010 in baseline Sharpe.

## 1. Study design and inputs

The two listings represent businesses with distinct operating exposures. JCI provides building technologies and related services. JNJ reports Innovative Medicine and MedTech segments. Their measured return correlation of 0.3132 is the relevant input for diversification in this pair. [JCI Form 10-K](https://www.sec.gov/Archives/edgar/data/833444/000083344425000097/jci-20250930.htm) · [JNJ Form 10-K](https://www.sec.gov/Archives/edgar/data/200406/000020040626000016/jnj-20251228.htm)

The baseline uses five monthly return moments from Appendix A.5.2 of the original numerical study. Its stated source is Yahoo Finance. A second calculation takes the last adjusted close in each calendar month from September 2021 through September 2026 and forms 60 paired simple returns. The two reconstructions differ slightly in all five moments. The largest change in an allocation is 0.0121 percentage points for the minimum-variance weight. [Archived equity inputs](../data/reported_moments.json) · [JCI history](https://finance.yahoo.com/quote/JCI/history/) · [JNJ history](https://finance.yahoo.com/quote/JNJ/history/)

The cash proxy averages monthly GS1M yields over the 61 price labels. FRED reports GS1M as a monthly average of business-day yields, expressed in annual percentage terms on an investment basis. The average is 3.769016% per year. Applying the effective-rate conversion $r_f=(1+0.037690163934426)^{1/12}-1$ gives 0.308786% per month. This fixed, full-window proxy supports a retrospective comparison of allocation lines. [FRED series and metadata](https://fred.stlouisfed.org/series/GS1M) · [Downloaded yields](../data/gs1m.csv) The [Federal Reserve H.15 daily observations](https://www.federalreserve.gov/datadownload/Output.aspx?rel=H15&series=bf17364827e38702b42a58cf8eaa3f78&lastobs=&from=&to=&filetype=csv&label=include&layout=seriescolumn) reproduce all 61 monthly values after rounding monthly means to 0.01 percentage point. The compounding rule above is a modelling convention.

### 1.1 Independent reconstruction of the inputs

| Measure | Appendix | Month-end reconstruction |
|---|---:|---:|
| Correlation | 0.313190 | 0.313368 |
| Minimum-variance JCI weight | 16.2554% | 16.2433% |
| Tangency JCI weight | 37.4749% | 37.4734% |
| Maximum monthly Sharpe | 0.213914 | 0.213900 |
| Minimax JCI weight | 39.5121% | 39.5107% |

The 19 December 2026 comparison uses 1,269 daily Treasury observations. Equity prices are in USD, with distributions reflected in adjusted closes. The archive contains the original moments but no dated raw vendor snapshot, so the small differences cannot be attributed to a particular revision. [All estimates](../results/source-comparison.csv)

To repeat the comparison, save the H.15 CSV above as `h15.csv` and the daily chart responses as [`jci.json`](https://query1.finance.yahoo.com/v8/finance/chart/JCI?period1=1630454400&period2=1790812800&interval=1d&events=div%2Csplits) · [`jnj.json`](https://query1.finance.yahoo.com/v8/finance/chart/JNJ?period1=1630454400&period2=1790812800&interval=1d&events=div%2Csplits)

```sh
python verify_sources.py --h15 h15.csv --jci jci.json --jnj jnj.json --output comparison.csv
```

## 2. Portfolio construction

Let $w$ be the JCI weight, with $0\leq w\leq1$. Write $\mu_i$ and $\sigma_i^2$ for the arithmetic mean and sample variance of monthly simple returns, and $c$ for sample covariance. The mean and variance of the fully invested risky portfolio are

$$
\mu_p(w)=w\mu_{JCI}+(1-w)\mu_{JNJ}
$$

$$
\sigma_p^2(w)=w^2\sigma_{JCI}^2+(1-w)^2\sigma_{JNJ}^2+2w(1-w)c.
$$

The minimum-variance weight is $(\sigma_{JNJ}^2-c)/(\sigma_{JCI}^2+\sigma_{JNJ}^2-2c)$ projected onto $[0,1]$. The maximum-Sharpe portfolio maximizes $(\mu_p-r_f)/\sigma_p$. The code evaluates the two endpoints and any feasible stationary point. It also checks both solutions against a grid with a 0.1-percentage-point step and the exact optimum coordinates. Because JCI has the larger estimated mean, the efficient risky branch runs from the variance minimum toward JCI. [Markowitz, 1952](https://doi.org/10.1111/j.1540-6261.1952.tb01525.x) · [Sharpe, 1966](https://doi.org/10.1086/294846)

An allocation with fraction $a\geq 0$ in the tangency portfolio has mean $r_f+a(\mu_T-r_f)$ and volatility $a\sigma_T$. Eliminating $a$ gives $\mu_c=r_f+0.213914\,\sigma_c$, with both mean and volatility in decimal monthly units. This is the capital allocation line for the specified two-stock universe. At $a=0$ the Sharpe ratio is undefined. At $a>1$ the illustrated line assumes borrowing at the same rate as lending. The 140% point corresponds to −40% cash and 52.46% JCI plus 87.54% JNJ as fractions of total capital. [Tobin, 1958](https://doi.org/10.2307/2296205) · [Sharpe, 1964](https://doi.org/10.1111/j.1540-6261.1964.tb02865.x) · [Cash allocation coordinates](../results/cash_allocation.csv)

## 3. Baseline results

| Portfolio | JCI weight | Mean monthly return | Monthly volatility | Monthly Sharpe |
|---|---:|---:|---:|---:|
| JNJ | 0.00% | 1.1880% | 5.1058% | 0.1722 |
| Minimum variance | 16.26% | 1.2928% | 4.9094% | 0.2004 |
| Tangency | 37.47% | 1.4296% | 5.2397% | 0.2139 |
| Equal weight | 50.00% | 1.5104% | 5.7078% | 0.2105 |
| JCI | 100.00% | 1.8328% | 8.7355% | 0.1745 |

At the reported moments, the minimum-variance portfolio dominates JNJ on both mean and volatility. Its mean is higher by 10.48 basis points per month and its volatility lower by 0.1964 percentage points. The tangency portfolio delivers the steepest allocation line, but its slope exceeds the equal-weight allocation line by only 0.00339. At 5.2397% volatility, the difference between those lines is about 1.78 basis points of mean monthly return. [Portfolio statistics](../results/portfolio_summary.csv)

![Risk–return frontier and the capital allocation line, with a dotted borrowing extension](../figures/frontier.png)

**Figure 1.** The solid and dashed risky branches meet at the minimum-variance point. The cash allocation line reaches the risky frontier at the tangency portfolio. Its dotted segment shows the borrowing scenario through 140% risky capital. [Coordinates](../results/frontier.csv)

## 4. Sensitivity and numerical audit

The scenarios change one input at a time. The cash-yield sweep runs from 0% to 8% annualized. The correlation sweep runs from −0.25 to 0.90 at fixed marginal variances. The mean-spread sweep runs from −1.50 to +2.00 percentage points per month, preserving the midpoint of the two asset means. All other inputs remain at baseline within each sweep.

| Scenario | JCI weight at minimum variance | JCI weight at maximum Sharpe |
|---|---:|---:|
| 0% annual cash yield | 16.26% | 32.41% |
| 8% annual cash yield | 16.26% | 48.41% |
| Equity correlation −0.25 | 29.85% | 37.07% |
| Equity correlation 0.90 | 0.00% | 42.89% |
| Monthly mean spread −1.50 pp | 16.26% | 0.00% |
| Monthly mean spread 0 pp | 16.26% | 16.26% |
| Monthly mean spread +2.00 pp | 16.26% | 100.00% |

Changing the return spread moves the tangency weight across both long-only boundaries. When the two means coincide, maximizing Sharpe reduces to minimizing volatility because both excess means are equal and positive. With the baseline sample moments, the 0.645-percentage-point monthly return spread is smaller than its 1.114-percentage-point standard error under an illustrative independent-month assumption. This scale comparison explains why uncertainty in the return inputs matters for interpreting the 37.47% weight. The scenario endpoints describe model responses. [Scenario grid and fixed-weight comparisons](../results/sensitivity.csv)

![Three panels showing JCI weight sensitivity to cash yield, equity correlation, and the monthly mean spread](../figures/sensitivity.png)

**Figure 2.** The dotted references mark the baseline input in each one-at-a-time sweep. With fixed marginal variances, the variance-minimizing JCI weight falls to zero when correlation reaches $\sigma_{JNJ}/\sigma_{JCI}$, about 0.5845 for this pair.

Rounding the equity means to six decimal places before portfolio aggregation changes the largest return entry in the 10-percentage-point grid by $4.44\times10^{-7}$ in decimal return units. The code separately checks the published minimum-variance weight, tangency weight, tangency Sharpe and mean yield against the source report's numerical comparison, using an absolute tolerance of $10^{-12}$. This verifies the reported-moment calculation at the precision of the archived inputs. [Weight grid](../results/weight_grid.csv) · [Analysis code](../analyze.py)

## 5. Choosing weights before the spread is known

An investor must choose a weight before learning which of the return assumptions was right. Define regret as the monthly Sharpe ratio sacrificed by using one fixed weight instead of the best long-only mix for the realised spread assumption. A loss of 0.01 here is a difference in ratios, not a 1% investment loss. This adapts [Savage’s minimax regret criterion](https://doi.org/10.1080/01621459.1951.10500768) to Sharpe shortfalls.

Write $m$ for the midpoint of the two monthly means and $s$ for the JCI minus JNJ spread. Holding the covariance matrix and cash rate fixed gives

$$
S(w,s)=\frac{m-r_f+(w-1/2)s}{\sigma(w)},\qquad
R(w,s)=\max_{0\le u\le1} S(u,s)-S(w,s).
$$

For any fixed weight, Sharpe is affine in the spread. The upper envelope over feasible portfolios is convex, so subtracting a fixed portfolio’s line leaves a convex regret function. Its maximum on a bounded interval occurs at one of the two endpoints. The [solver](../regret.py) therefore needs only two conditional optimisations for each radius. It compares the long-only boundaries, the endpoint optima and the weight at which the two losses coincide. Let $A,B$ denote the JCI and JNJ variances and $C$ their covariance. For positive radius the derivative of low minus high regret has the sign of $(1-w)(B+C)+w(A+C)$. The reported positive covariance permits at most one crossing. With sufficiently negative covariance in a local price series, the derivative can change sign. The solver splits at that turning point and bisects each monotone interval separately.

### 5.1 The cost of protecting against estimation error

A one-standard-error radius of 111.39 basis points around the estimated monthly spread of 64.48 basis points gives endpoints near −46.91 and +175.87 basis points. The corresponding optimal JCI allocations are **5.09% and 100%**. The uncertainty set uses the independent-month scale from Section 4. Its width is a stress parameter, with the midpoint return and covariance held fixed throughout.

| Fixed allocation | JCI weight | Baseline Sharpe | Loss at low spread | Loss at high spread | Worst loss |
|---|---:|---:|---:|---:|---:|
| Minimax regret | 39.51% | 0.21381 | 0.04644 | 0.04644 | 0.04644 |
| Baseline tangency | 37.47% | 0.21391 | 0.04173 | 0.05093 | 0.05093 |
| Equal weight | 50.00% | 0.21052 | 0.07175 | 0.02770 | 0.07175 |
| Minimum variance | 16.26% | 0.20043 | 0.00528 | 0.11435 | 0.11435 |

![JCI weight and worst Sharpe loss over 81 spread-error radii. The minimax weight stays near 40 percent beyond one standard error.](../figures/regret.png)

**Figure 3.** At the one-standard-error mark, shifting 2.04 percentage points towards JCI sacrifices 0.00010 of baseline Sharpe and reduces worst-case regret by **8.83%**. The two endpoints expose opposite weaknesses. Equal weighting suffers most when JCI disappoints. Minimum variance fares worst when its return advantage widens. The minimax solution balances the two losses, even though the optimal portfolio at either extreme looks very different. [All 324 comparisons](../results/regret.csv) · [Independent grid checks](../test_regret.py)

### 5.2 Allocation stability and the cost of estimation error

Doubling the spread uncertainty radius from one to two standard errors moves the minimax JCI weight from 39.51% to 39.48%. Yet its worst-case Sharpe shortfall rises from 0.0464 to 0.1323. At the wider radius the best portfolios at the two extremes invest entirely in opposite stocks. The fixed allocation stays close to 40% in JCI because it balances those competing losses, even as both become more costly. [Underlying estimates](../results/regret.csv)

## 6. Interpretation and reproduction

Moving from equal weights to the tangency portfolio gives up 8.08 basis points of mean monthly return while reducing monthly volatility by about 0.47 percentage points. Volatility falls proportionately more than excess return, so the Sharpe ratio rises slightly. The allocation depends heavily on the assumed spread. Holding the midpoint fixed and reducing JCI’s monthly return advantage from 64.48 basis points to zero brings its tangency weight from 37.47% down to 16.26%. The calculations assume monthly rebalancing and exclude taxes, trading costs and borrowing spreads above the Treasury yield.

Run `python analyze.py` after installing [the figure dependency](../requirements.txt). A local equity file can be supplied with `python analyze.py --prices PATH --no-figures`. Use columns `date,jci,jnj`, one row per month from September 2021 through September 2026 in ascending order, and a consistent monthly adjusted-close convention across both assets. The script places price-based outputs in `local-run/` by default and checks dates and positive prices before calculating returns.


## References

- Markowitz, H. (1952). [Portfolio selection](https://doi.org/10.1111/j.1540-6261.1952.tb01525.x). *Journal of Finance*, 7(1), 77–91.
- Tobin, J. (1958). [Liquidity preference as behavior towards risk](https://doi.org/10.2307/2296205). *Review of Economic Studies*, 25(2), 65–86.
- Sharpe, W. F. (1964). [Capital asset prices: A theory of market equilibrium under conditions of risk](https://doi.org/10.1111/j.1540-6261.1964.tb02865.x). *Journal of Finance*, 19(3), 425–442.
- Sharpe, W. F. (1966). [Mutual fund performance](https://doi.org/10.1086/294846). *Journal of Business*, 39(1, Part 2), 119–138.
- Savage, L. J. (1951). [The theory of statistical decision](https://doi.org/10.1080/01621459.1951.10500768). *Journal of the American Statistical Association*, 46(253), 55–67.
