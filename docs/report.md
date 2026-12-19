# Diversification and Weight Sensitivity in a Two-Stock Portfolio

*Mean–variance optimization, Sharpe ratio sensitivity and minimax regret for JCI and JNJ*

[简体中文](report.zh-CN.md) · [Project overview](../README.md)

**Keywords**  Efficient frontier · Sharpe ratio · Minimax regret

## Abstract

For Johnson Controls International and Johnson & Johnson, the maximum-Sharpe portfolio gains only 0.0034 in monthly Sharpe over equal weighting. Yet the cost of missing the optimal weight depends sharply on the direction of the return error. A minimax analysis based on 60 monthly returns places 39.51% in JCI when the spread may vary by one standard error. This reduces the largest Sharpe shortfall by 8.83% relative to the baseline optimum, at a cost of 0.00010 in baseline Sharpe.

## Research question and contribution

A manager who reports an optimal equity weight to two decimal places makes a precise statement about a calculation. The economically important part of that statement is harder to see. How much of the portfolio could change hands before the choice materially altered the investment opportunity? The answer depends on the shape of the frontier near the optimum, the amount of risk the manager can take and the information used to estimate expected returns. Each of these has a different unit of measurement. A change of ten points in a portfolio weight may correspond to a fraction of a basis point in expected return at a specified risk budget.

The comparison starts from two familiar benchmarks. The first holds equal dollar amounts in the two companies. The second chooses the least volatile mix subject to full investment in equities. Both are feasible before an investor takes a view on the difference in expected returns. They economise on different inputs. Equal weights dispense with estimates of the covariance matrix as well as the means, while a variance minimum still requires an estimate of how the stocks move together. Comparing them with a tangency portfolio makes it possible to price the additional information each optimisation step requires.

The empirical importance of this distinction extends beyond a pair of stocks. Across seven datasets, DeMiguel, Garlappi and Uppal (2009) found no consistent winner over equal weighting among fourteen models on their out-of-sample criteria. The present design approaches the comparison from inside the estimation window. Even if an investor accepted every point estimate, how large would the potential gain be? This establishes a gross margin against which the effects of rounding, estimation and implementation can be judged. The comparison with the published out-of-sample evidence concerns the research question. The two-stock exercise measures a different quantity.

Two features make this pair informative. JCI has both the higher mean and the higher variance. Its estimated covariance with JNJ is small enough to support an interior variance minimum, yet the return spread is large enough to push the tangency portfolio well beyond that minimum. This separates two reasons to own the same stock. The first units of JCI diversify JNJ exposure. Further purchases increase volatility and earn their place through expected excess return. The breakpoint between these explanations is observable in portfolio weights.

The analysis proceeds by changing one decision at a time. First it decomposes risk inside a fully invested stock portfolio. It then adds cash to put competing mixes on a common volatility budget. Finally it considers the choice of a fixed weight before the return spread is known. Holding the covariance matrix constant through the last step keeps the cost of a mistaken return ranking separate from the cost of a mistaken risk model. The same portfolio can perform well on one dimension and poorly on another.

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

### 1.2 Information preserved by the archive

For a constant-weight policy rebalanced at the beginning of every month, each monthly return is a linear combination of the two realised simple returns. Taking the arithmetic mean commutes with this operation. Expanding the sum of squared deviations gives the same result for sample variance as applying the quadratic form to the sample covariance matrix. Consequently the five archived numbers suffice to recover the entire in-sample mean–variance diagram, including the performance of weights that were never tabulated in the original comparison. A monthly return observation contributes once to this calculation regardless of where it falls in the window.

Time ordering becomes essential for other performance measures. Permuting the sixty paired rows together leaves the diagram unchanged while changing the sequence of drawdowns. Under a buy-and-hold mandate the portfolio weights drift with relative prices. After a month in which JCI appreciates faster than JNJ, the following month begins with a larger JCI weight. An estimate of actual turnover from restoring the target must account for this drift. A single difference between two target allocations measures the size of an initial switch, a distinct quantity from the volume traded by a policy over five years.

The treatment of cash also fixes the meaning of the estimates. Sixty holding periods need sixty beginning-of-period cash returns for a historical trading simulation. Here the sixty-one yield labels cover the full price window and supply one constant opportunity cost. Subtracting a constant changes the sample mean without changing return variance. Subtracting a time-varying cash return would introduce its own variance and its covariance with the equity portfolio. Those are extra moments. This is why the slope comparisons can be replicated from the archive even though a realised series of monthly excess returns would require further data.

The independent price reconstruction tests the mapping from a particular vendor convention to the reported inputs. Its small weight differences provide a useful scale for data processing error. The statistical uncertainty explored in Section 5 arises even if the inputs are transcribed perfectly. The former comparison asks how closely two implementations recover the same sample. The latter asks how costly it would be to rely on that sample for an unknown return spread.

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

### 2.1 The return to a funded trade

A convenient way to study the frontier is to begin with one unit of JNJ and fund every purchase of JCI by selling an equal amount of JNJ. Write $X=R_{JCI}-R_{JNJ}$ for the return on this trade, $V=\mathrm{Var}(X)$ and $m$ for the interior minimum-variance weight. Then $R_p=R_{JNJ}+wX$. The covariance of JNJ with the trade is negative because the sale removes more JNJ variance than the purchase adds through covariance. At the minimum, the covariance of the portfolio with the next unit of the trade is exactly zero. Completing the square gives

$$
\mathrm{Var}(R_p)=\mathrm{Var}(R_m)+V(w-m)^2,\qquad
E[R_p]=E[R_m]+(w-m)E[X].
$$

This representation separates the position that hedges JNJ from an active position in the spread. A ten-percentage-point move away from the minimum in either direction adds the same variance. In the direction of JCI the mean rises by 6.45 basis points per month. In the opposite direction it falls by the same amount. Where both positions are feasible, a vertical comparison at the same volatility reveals exactly twice this difference. The lower branch of the frontier has a direct interpretation as the price of taking the opposite side of a funded trade.

For a concrete comparison, reflect the all-JNJ portfolio across the variance minimum. The second portfolio holds twice the minimum-variance weight, or 32.51% in JCI. Its volatility is identical to that of JNJ and its mean exceeds JNJ's by about 20.97 basis points a month. The comparison requires neither borrowing nor a cash position. It also explains why replacing a substantial amount of the less volatile security with the more volatile one can leave portfolio volatility unchanged. At first the purchase removes exposure correlated with the existing position. Past the minimum it rebuilds risk at exactly the rate implied by the squared distance.

The mirror construction stops when a reflected weight crosses a long-only boundary. At 50% JCI the matching weight would be about −17.49%. In that region the equal-risk comparison must introduce another instrument or permit short sales. Section 3 uses cash to retain the long-only restriction. The difference between these constructions matters whenever a mandate requires full investment in a specified set of equities.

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

### 3.1 Capital weights and contributions to risk

A portfolio with equal capital allocations need not spread its volatility evenly. To measure each holding's contribution, treat the dollar positions as independently scalable and differentiate volatility with respect to each. Multiplying each derivative by its position gives a contribution in volatility units. Dividing by total volatility yields JCI's fractional contribution

$$
q_J(w)=\frac{w[w\sigma_{JCI}^2+(1-w)c]}{\sigma_p^2}.
$$

The two shares add to one because the weighted sum of the two asset covariances with the portfolio equals portfolio variance. Each holding receives its own variance term and one copy of the cross term. This allocation is particularly informative when the manager wants to identify a concentration of common risk. Selling a holding also removes part of its covariance with the rest of the book. Ranking the positions by standalone volatility alone would miss this effect.

At equal capital weights JCI accounts for 69.28% of volatility. Reducing its capital share to the tangency weight takes that contribution to 50.96%. The proximity to equal risk contributions can be explained by solving for the latter directly. The identical covariance terms cancel when the contributions are equated, leaving $w\sigma_{JCI}=(1-w)\sigma_{JNJ}$. This gives 36.89% in JCI. A rule based only on marginal volatilities comes within six tenths of a percentage point of a rule using both means, the covariance and the cash rate.

This coincidence provides a diagnostic for the role of expected returns. At the equal-contribution weight, the two marginal contributions to volatility are proportional to standalone volatilities. Tangency requires expected excess returns to be proportional to these same marginal contributions. The two rules therefore agree when the individual Sharpe ratios coincide, assuming positive premia. Here those ratios are 0.1745 and 0.1722. The small advantage of JCI tilts the tangency allocation slightly above the equal-contribution point. Changing the return spread leaves the risk contributions at a given weight untouched while potentially moving the tangency portfolio far away.

At the variance minimum the relevant equality is between marginal contributions per additional dollar. Multiplying equal marginal contributions by unequal holdings makes each risk share equal to its capital share. Thus 16.26% of capital carries 16.26% of risk at the variance minimum. An investor can ask for equal dollar positions, equal total contributions or equal marginal contributions. These are three distinct mandates with observable consequences even in a universe of two stocks.

### 3.2 Financing every mix at the same volatility

Set the monthly volatility budget to the minimum attainable with fully invested equity, 4.9094%. This choice permits every competing equity portfolio to reach the target by lending. For an equity mix with volatility $\sigma$, put $\sigma_m/\sigma$ of capital in that mix and the remainder in cash. The resulting expected return is the cash rate plus the target volatility times the mix's Sharpe ratio. The risky weights in the first column below are internal equity weights. The next three columns describe the investor's entire balance sheet.

| JCI in equities | JCI in account | JNJ in account | Cash | Monthly mean | JCI share of risk |
|---:|---:|---:|---:|---:|---:|
| 16.26% | 16.26% | 83.74% | 0.00% | 1.2928% | 16.26% |
| 30.00% | 29.16% | 68.04% | 2.80% | 1.3514% | 38.42% |
| 37.47% | 35.11% | 58.58% | 6.30% | 1.3590% | 50.96% |
| 40.00% | 36.91% | 55.37% | 7.71% | 1.3582% | 54.99% |
| 50.00% | 43.01% | 43.01% | 13.99% | 1.3423% | 69.28% |

At this scale the return gain from moving from the minimum to the financed tangency position is 6.62 basis points per month. Moving from financed equal weights yields 1.67 basis points. Moving from a round 40% equity weight yields just 0.077 basis points. A requirement to hold exactly the optimised weight would therefore spend most of its precision distinguishing portfolios with essentially the same expected compensation for risk. A restriction on concentration could still distinguish them sharply. A 55% cap on JCI's risk share admits the 40% mix by a small margin and excludes equal weights.

The cash column reveals why the difference in raw equity returns can point the other way. Equal weighting has the higher equity mean, but consumes more risk per dollar. The volatility constraint forces the investor to put almost fourteen cents of every dollar into cash, compared with just over six cents for the tangency portfolio. That difference in earning assets reverses the mean ranking. The earlier comparison at 5.2397% volatility finds a slightly larger gain because it scales both lines to a higher risk budget. [Full risk allocation table](../results/budgets.csv)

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

### 4.1 Inverting the objective function

An optimiser takes a set of inputs and returns a preferred weight. An investor with an existing position often has the inverse problem. For a specified performance tolerance, which positions can be retained? Define the tolerance as an absolute reduction in monthly Sharpe relative to the maximum. A tolerance of 0.001 at the volatility budget in Section 3 corresponds to about 0.49 basis points of expected monthly return. Attaching a unit to the tolerance lets a portfolio manager choose the economic scale of the comparison before seeing the resulting range of weights.

Write $h$ for the maximum Sharpe less the tolerance, $e$ for JNJ's excess mean and $s$ for JCI's mean advantage. At baseline both excess means are positive and all the floors considered here are positive. Squaring the inequality therefore preserves the direction of the comparison. An acceptable position satisfies

$$
(h^2 V-s^2)w^2+2[h^2(c-\sigma_{JNJ}^2)-es]w+
h^2\sigma_{JNJ}^2-e^2\leq 0.
$$

The leading coefficient is positive for these calibrations. The two roots bound the acceptable set, intersected with the feasible interval. The calculation retains full precision until the last step. An independent membership check evaluates the original ratio at 10,001 positions for each floor. This check would detect an erroneous sign from squaring or a switch between proportions and percentages. [Calculation](../decision.py) · [Tests](../test_decision.py)

| Monthly Sharpe loss allowed | Lower JCI weight | Upper JCI weight | Width in percentage points |
|---:|---:|---:|---:|
| 0.0001 | 35.51% | 39.48% | 3.97 |
| 0.001 | 31.41% | 44.00% | 12.59 |
| 0.005 | 24.29% | 53.02% | 28.72 |
| 0.010 | 19.10% | 60.78% | 41.67 |

The first row is informative about numerical precision. Even a tolerance worth roughly five hundredths of one basis point in monthly mean at the common risk budget admits positions nearly four percentage points apart. Relaxing the tolerance tenfold more than triples the width. This pattern follows from a local expansion of the objective. At an interior maximum the first derivative vanishes. The leading loss is proportional to squared distance, so the range grows approximately with the square root of the tolerance. The exact bounds begin to look asymmetric as the tolerance increases because volatility changes along the frontier.

An investor starting at equal weights faces a further choice. With the 0.001 tolerance, the closest acceptable weight is about 44%. A sale of six percentage points of JCI reaches the target region, less than half the sale needed to reach the precise optimum. With the 0.005 tolerance the existing position already qualifies. This is a direct way to combine a performance target with a preference for smaller trades. A different starting position would select a different edge of the same interval. [Unrounded bounds](../results/bands.csv)

### 4.2 The price of changing the target

Consider the account already financed at the common volatility budget with an equal split inside the equity allocation. Reaching the financed tangency portfolio entails selling about 7.89% of account value in JCI, using about 7.68% of cash and buying about 15.58% in JNJ. Absolute equity orders sum to about 23.47% of the account. The gross one-month improvement in expected return is 1.67 basis points of account value. Charging the same proportional cost on each dollar bought or sold gives a break-even cost of roughly 7.1 basis points per dollar traded. The denominator counts both orders and excludes a fee on the cash leg.

For the financed 40% mix, moving to tangency entails selling about 1.80% in JCI and buying 3.21% in JNJ. The expected improvement is sufficiently small that a charge of about 1.54 basis points per dollar traded absorbs it over one month. This contrast follows from the local shape of the objective. Order size shrinks approximately linearly as the starting portfolio approaches tangency, whereas the available performance gain shrinks quadratically. The closer the initial mix, the lower the unit cost that can exhaust the gain.

These thresholds compare a one-time adjustment with a single month's modelled benefit. For a longer holding horizon, an investor would need to model the duration of the expected advantage, rebalancing trades in both strategies and the path of the cash account. Multiplying the first month's benefit by twelve assumes that the same opportunity recurs without additional implementation costs. The one-period calculation instead identifies the inputs a longer evaluation would have to estimate, with a separate observable threshold for each starting account.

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

### 5.3 Expected returns implicit in a portfolio

There is a complementary way to interpret the benchmark portfolios. Suppose an observer sees the holdings, knows the covariance matrix and the opportunity cost of cash, and accepts the average of the two equity means. What return spread would make the observed position optimal? This question converts a disagreement about quantities into a disagreement about expected returns. The restriction on the midpoint is essential. Without it, scaling both excess returns by the same positive factor would preserve the tangency weight, so the size of the spread could not be recovered from the position.

Let $A$ denote the midpoint of the two excess means, $v(w)$ portfolio variance and $u(w)=V(w-m)$ half its derivative. The numerator of the Sharpe ratio is $A+(w-1/2)s$. Differentiating the ratio and setting its derivative to zero gives

$$
s(w)=\frac{A u(w)}{v(w)-(w-1/2)u(w)}.
$$

The denominator equals the covariance between the proposed portfolio and the equal-weight portfolio. It is positive throughout the feasible range for these inputs. As the assumed spread increases, the marginal attraction of adding JCI therefore increases at every fixed weight. At an interior optimum this expression gives a unique supporting spread. At the endpoints it gives the spread where a constraint first binds. All more extreme views in the same direction lead to the same boundary position.

| JCI position | Supporting monthly spread, basis points |
|---:|---:|
| 0% | −72.63 or lower |
| 16.26% | 0.00 |
| 30% | 44.62 |
| 37.47% | 64.49 |
| 39.51% | 69.47 |
| 40% | 70.64 |
| 50% | 92.65 |
| 100% | 165.95 or higher |

The equal-weight benchmark has two distinct interpretations. It can be chosen deliberately to avoid estimating any inputs. If an observer insists on explaining it through the tangency model, however, the same holdings encode a monthly JCI advantage about 28 basis points larger than the one measured here. The holdings alone cannot reveal which decision process produced them. The calculation gives a way to test whether a stated return view is consistent with a proposed trade. [Inverted spreads](../results/implied.csv)

The distances to the two boundaries also explain the asymmetry of the regret problem. Starting at 64.49 basis points, another 101.46 basis points reaches the all-JCI threshold, while a fall of about 137.12 basis points is needed to reach all JNJ. A symmetric uncertainty radius of 111.39 basis points crosses only the upper threshold. At the favourable endpoint the best feasible position is already constrained, whereas the unfavourable endpoint still rewards a modest holding of JCI for diversification. As the radius expands further, the lower endpoint also becomes constrained and the shape of the comparison changes again.

### 5.4 Distinguishing shrinkage from protection against regret

A natural response to an imprecisely estimated premium is to pull it toward zero. Consider retaining only half the estimated spread while preserving the midpoint. The resulting input is 32.24 basis points per month. Substituting that spread into the tangency calculation gives a JCI position of 25.81%. Retaining three quarters gives 31.34%. As the retained fraction falls to zero the position converges to the variance minimum. This family of portfolios attaches progressively less importance to the ranking of historical means and places more weight on the risk estimate.

The minimax position moves in the opposite direction. It can be rationalised after the fact by a supporting spread of 69.47 basis points, higher than the sample estimate. Its construction requires no upward revision of the central forecast. Under the lower endpoint the baseline position loses 0.04173 in Sharpe relative to the best feasible portfolio. Under the upper endpoint it loses 0.05093. Buying a little more JCI reduces the larger loss at the expense of increasing the smaller one. The criterion stops trading when the two shortfalls meet. Shrinkage changes the central input, whereas minimax regret changes the rule for evaluating the consequences of being wrong.

A manager might combine these considerations by requiring the final portfolio to stay inside a baseline performance band. With a tolerance of 0.001 the unconstrained minimax solution already passes. With a tolerance of 0.0001 it lies just outside the upper bound of 39.48%. Over that narrow interval the adverse high-spread loss is falling as the weight increases toward the crossing. The constrained solution therefore lands at the upper bound. Even the fourth decimal place of an objective can be interpreted as a concrete restriction once it is tied to a decision about acceptable losses.

### 5.5 Empirical design for a subsequent trading comparison

A prospective comparison would record three quantities on each decision date. The first is the estimated spread and its distance to the thresholds that imply a change of position. The second is the current weight after market movements and its distance to the admissible band. The third is the cost of reaching the nearest admissible position. This sequence distinguishes a revision to forecasts from a passive drift in holdings. It also allows a benchmark that updates estimates every month while trading only when a performance boundary is crossed.

One feasible design would fix a sixty-month estimation window and calculate each portfolio with information available at the preceding month-end. A parallel account would maintain equal equity weights using the same cash and execution conventions. Each account would begin the next period with its own realised holdings, credit distributions consistently and debit trading costs on the absolute value of orders. Performance could then be attributed to the stock mix, the cash fraction and execution separately. Publishing both gross and net results would show whether a difference in performance arose in forecasting or in implementation.

The first sixty returns in this archive would supply the initial estimates in that design. Evaluating the next decision needs a subsequent observation. Using the same sixty months for both stages would grant the optimiser access to future returns relative to every trade inside the window. The present comparison instead yields an explicit set of predictions to test. At the estimated inputs, rounding near the peak has a small economic cost, reducing risk concentration can have a large effect on exposure, and the direction of a robust tilt depends on the loss function. Each prediction has a separate observable counterpart in a longer return history.

### 5.6 Joint performance and concentration constraints

The several diagnostics can be combined in a single allocation problem. Suppose a mandate limits JCI to half of total volatility, permits a monthly Sharpe sacrifice of 0.001 and requires the smallest possible trade from an equal-weight equity position. The performance band alone permits a position as high as 44.00%. Equal risk contributions occur at 36.89%. For these positive covariances, subtracting JNJ's contribution from JCI's leaves a numerator that rises continuously with the weight. The concentration ceiling therefore binds first when moving up from the lower edge of the performance band.

The feasible set extends from 31.41% to 36.89%. Its upper endpoint minimises turnover from the original 50% holding. The result would be different for an account starting at 30%. The nearest admissible point for that account lies at the lower endpoint, where the return requirement binds. Two accounts with identical market expectations, a common performance objective and the same risk limit can finish almost five and a half percentage points apart simply because they started with different assets. This is one reason that agreement on the model need not produce a single executed portfolio.

Adding a cash reserve changes the dollar holdings in this example while leaving the concentration test intact. Both risk contributions scale by the same factor, and their shares remain constant. A manager could therefore settle the stock split first and then scale total exposure to the volatility budget. If the mandate instead capped the dollar amount invested in JCI as a fraction of total wealth, these two decisions would interact. A sufficiently large cash reserve could make a higher internal JCI weight admissible.

The exercise connects the curvature of the frontier to the institution responsible for implementing a trade. Forecasts determine the performance band. The risk mandate clips that band. Existing inventory selects a point within the remaining interval. Reporting each step makes a subsequent revision interpretable. A change in the chosen weight may follow from a new forecast, a change in the risk limit or simply from having inherited a different starting position.

## 6. Interpretation and reproduction

Moving from equal weights to the tangency portfolio gives up 8.08 basis points of mean monthly return while reducing monthly volatility by about 0.47 percentage points. Volatility falls proportionately more than excess return, so the Sharpe ratio rises slightly. The allocation depends heavily on the assumed spread. Holding the midpoint fixed and reducing JCI’s monthly return advantage from 64.48 basis points to zero brings its tangency weight from 37.47% down to 16.26%. The calculations assume monthly rebalancing and exclude taxes, trading costs and borrowing spreads above the Treasury yield.

Run `python analyze.py` after installing [the figure dependency](../requirements.txt). A local equity file can be supplied with `python analyze.py --prices PATH --no-figures`. Use columns `date,jci,jnj`, one row per month from September 2021 through September 2026 in ascending order, and a consistent monthly adjusted-close convention across both assets. The script places price-based outputs in `local-run/` by default and checks dates and positive prices before calculating returns.


## References

- Markowitz, H. (1952). [Portfolio selection](https://doi.org/10.1111/j.1540-6261.1952.tb01525.x). *Journal of Finance*, 7(1), 77–91.
- Tobin, J. (1958). [Liquidity preference as behavior towards risk](https://doi.org/10.2307/2296205). *Review of Economic Studies*, 25(2), 65–86.
- Sharpe, W. F. (1964). [Capital asset prices: A theory of market equilibrium under conditions of risk](https://doi.org/10.1111/j.1540-6261.1964.tb02865.x). *Journal of Finance*, 19(3), 425–442.
- Sharpe, W. F. (1966). [Mutual fund performance](https://doi.org/10.1086/294846). *Journal of Business*, 39(1, Part 2), 119–138.
- Savage, L. J. (1951). [The theory of statistical decision](https://doi.org/10.1080/01621459.1951.10500768). *Journal of the American Statistical Association*, 46(253), 55–67.
- DeMiguel, V., Garlappi, L., & Uppal, R. (2009). [Optimal versus naive diversification](https://doi.org/10.1093/rfs/hhm075). *Review of Financial Studies*, 22(5), 1915–1953.
