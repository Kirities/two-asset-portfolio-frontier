# 双股票组合的分散化收益与权重敏感性

[English](README.md) · [研究报告](docs/report.zh-CN.md)

在江森自控（JCI）与强生（JNJ）的两股组合中，将 JCI 权重从 50% 降至 37.47%，月度夏普比率仅从 0.2105 升至 0.2139。若目标是让波动率最低，JCI 的权重则降至 16.26%。下表依据原报告中 60 个月的收益统计量计算，两个组合均只做多。

| 组合 | JCI 权重 | 月均收益率 | 月度波动率 | 月度夏普比率 |
|---|---:|---:|---:|---:|
| JNJ | 0.00% | 1.1880% | 5.1058% | 0.1722 |
| 最小方差 | 16.26% | 1.2928% | 4.9094% | 0.2004 |
| 最高夏普 | 37.47% | 1.4296% | 5.2397% | 0.2139 |
| 等权 | 50.00% | 1.5104% | 5.7078% | 0.2105 |
| JCI | 100.00% | 1.8328% | 8.7355% | 0.1745 |

与只持有强生相比，最小方差组合的月度波动率相对下降 **3.85%**，月均收益率提高 10.48 个基点。若假设两股预期收益率相同，最高夏普组合与最小方差组合重合。

![JCI–JNJ 仅做多前沿，标出现金代理、最小方差点、切点及借款延伸段](figures/frontier.png)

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
