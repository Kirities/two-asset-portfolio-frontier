# 双股票组合的分散化收益与权重敏感性

[English](README.md) · [研究报告](docs/report.zh-CN.md)

这项量化案例研究以江森自控（JCI）和强生（JNJ）的 60 期月收益为基础，重建仅做多条件下的均值–方差前沿，求出双股票资产池中的最优资本配置线，并检验现金利率、股票相关性与预期收益差对最优权重的影响。

| 组合 | JCI 权重 | 月均收益率 | 月度波动率 | 月度夏普比率 |
|---|---:|---:|---:|---:|
| JNJ | 0.00% | 1.1880% | 5.1058% | 0.1722 |
| 最低方差 | 16.26% | 1.2928% | 4.9094% | 0.2004 |
| 最高夏普 | 37.47% | 1.4296% | 5.2397% | 0.2139 |
| 等权 | 50.00% | 1.5104% | 5.7078% | 0.2105 |
| JCI | 100.00% | 1.8328% | 8.7355% | 0.1745 |

与单持 JNJ 相比，最低方差组合的月度波动率**相对降低 3.85%**，估计月均收益率提高 10.48 个基点。切点组合的月度夏普比率比等权组合**高 0.0034**。其股票权重对估计收益差尤为敏感。

![JCI–JNJ 仅做多前沿，标出现金代理、最低方差点、切点及借款延伸段](figures/frontier.png)

## 复现研究

```sh
python -m pip install -r requirements.txt
python analyze.py
```

运行 `python analyze.py --no-figures` 可仅用 Python 标准库重建结果表。基准分析采用[原报告中的股票收益统计量](data/reported_moments.json)和 [61 期 GS1M 月度观测值](data/gs1m.csv)。[研究报告](docs/report.zh-CN.md)说明了数据范围和本地复权价格文件的使用方法。

- [组合统计](results/portfolio_summary.csv)和[汇总指标](results/summary.json)
- [有效前沿坐标](results/frontier.csv)和[现金配置表](results/cash_allocation.csv)
- [敏感性图](figures/sensitivity.png)和[情景网格](results/sensitivity.csv)
- [每十个百分点的配置网格与舍入核对](results/weight_grid.csv)
