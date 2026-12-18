# Diversification and Weight Sensitivity in a Two-Stock Portfolio

[简体中文](report.zh-CN.md) · [Project overview](../README.md)

## Abstract

This report examines the risk reduction from combining Johnson Controls International (JCI) and Johnson & Johnson (JNJ), and the value of estimating an exact allocation. The baseline uses reported equity moments for 60 monthly returns and a cash proxy independently rebuilt from 61 one-month Treasury constant-maturity yields. The minimum-variance allocation reduces volatility by 3.85% relative to the less volatile stock, JNJ. The maximum-Sharpe allocation assigns 37.47% to JCI and improves the monthly Sharpe ratio by 0.0034 relative to equal weighting. Scenario analysis attributes most of the observed variation in the tangency weight across the tested ranges to the assumed equity return spread.

## 1. Study design and inputs

The two listings represent businesses with distinct operating exposures. JCI provides building technologies and related services. JNJ reports Innovative Medicine and MedTech segments. Their measured return correlation of 0.3132 is the relevant input for diversification in this pair. [JCI Form 10-K](https://www.sec.gov/Archives/edgar/data/833444/000083344425000097/jci-20250930.htm) · [JNJ Form 10-K](https://www.sec.gov/Archives/edgar/data/200406/000020040626000016/jnj-20251228.htm)

The source report attributes its equity data to Yahoo Finance and describes 61 monthly adjusted-close price labels from September 2021 through September 2026, yielding 60 simple returns. The supplied material includes the means, sample variances and covariance in its numerical comparison appendix. These five values are the equity inputs for this reconstruction. The publishable inputs consist of those moments and the downloaded Treasury series. The equity calculations start at the moment estimates. The optional price-input path starts one step earlier and computes the moments from monthly adjusted closes. [Archived equity inputs](../data/reported_moments.json) · [JCI history](https://finance.yahoo.com/quote/JCI/history/) · [JNJ history](https://finance.yahoo.com/quote/JNJ/history/)

The cash proxy averages monthly GS1M yields over the 61 price labels. FRED reports GS1M as a monthly average of business-day yields, expressed in annual percentage terms on an investment basis. The average is 3.769016% per year. Applying the effective-rate conversion $r_f=(1+0.037690163934426)^{1/12}-1$ gives 0.308786% per month. This fixed, full-window proxy supports a retrospective comparison of allocation lines. [FRED series and metadata](https://fred.stlouisfed.org/series/GS1M) · [Downloaded yields](../data/gs1m.csv)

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

## 5. Interpretation and reproduction

Moving from equal weights to the tangency portfolio gives up 8.08 basis points of mean monthly return while reducing monthly volatility by about 0.47 percentage points. Volatility falls proportionately more than excess return, so the Sharpe ratio rises slightly. The allocation depends heavily on the assumed spread. Holding the midpoint fixed and reducing JCI’s monthly return advantage from 64.48 basis points to zero brings its tangency weight from 37.47% down to 16.26%. The calculations assume monthly rebalancing and exclude taxes, trading costs and borrowing spreads above the Treasury yield.

Run `python analyze.py` after installing [the figure dependency](../requirements.txt). A local equity file can be supplied with `python analyze.py --prices PATH --no-figures`. Use columns `date,jci,jnj`, one row per month from September 2021 through September 2026 in ascending order, and a consistent monthly adjusted-close convention across both assets. The script places price-based outputs in `local-run/` by default and checks dates and positive prices before calculating returns.
