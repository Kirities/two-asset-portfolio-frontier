# 双股票组合的分散化收益与权重敏感性

*江森自控与强生的均值—方差优化、夏普比率敏感性与最小最大后悔准则*

[English](README.md) · [研究报告](docs/report.zh-CN.md) · [分析代码](analyze.py)

投资者可以追求最低波动率、最高单位风险超额收益，也可以优先控制预期收益估错时的损失。研究以江森自控和强生的 60 个月收益统计量为基础，将三种目标下的最优配置与等权组合比较，衡量精确估计权重的实际价值。

![收益差误差半径为一个标准误时，最小最大后悔值组合持有 39.51% 的江森自控股票](overview.svg)

[导读图数据](results/regret.csv) · [绘图代码](tools/render_overview.py)

## 组合权重与风险调整后收益

从等权组合出发，将 **12.53 个百分点**的权重从江森自控（JCI）转向强生（JNJ），月度夏普比率仅提高 **0.0034**，从 0.2105 升至 0.2139。夏普比率最高时，JCI 占组合的 37.47%，是最小方差组合中 JCI 权重（16.26%）的两倍多。两种配置均基于 60 个月的收益统计量，且只允许做多。

| 组合 | JCI 权重 | 月均收益率 | 月度波动率 | 月度夏普比率 |
|---|---:|---:|---:|---:|
| JNJ | 0.00% | 1.1880% | 5.1058% | 0.1722 |
| 最小方差 | 16.26% | 1.2928% | 4.9094% | 0.2004 |
| 最高夏普 | 37.47% | 1.4296% | 5.2397% | 0.2139 |
| 等权 | 50.00% | 1.5104% | 5.7078% | 0.2105 |
| JCI | 100.00% | 1.8328% | 8.7355% | 0.1745 |

与只持有强生相比，最小方差组合的月度波动率相对下降 **3.85%**，月均收益率提高 10.48 个基点。若假设两股预期收益率相同，最高夏普组合与最小方差组合重合。

![JCI–JNJ 仅做多前沿，标出现金代理、最小方差点、切点及借款延伸段](figures/frontier.png)

### 收益不确定时的固定配置

允许月收益差向任一方向偏离一个标准误时，将 **39.51%** 配置给 JCI，可使最大夏普比率损失比基准切点组合降低 **8.83%**。[模型](regret.py) · [情景结果](results/regret.csv) · [图表](figures/regret.png)

## 复现研究

```sh
python -m pip install -r requirements.txt
python analyze.py
python -m unittest -v
```

运行 `python analyze.py --no-figures` 可仅用 Python 标准库重建结果表。基准分析采用[原报告中的股票收益统计量](data/reported_moments.json)和 [61 期 GS1M 月度观测值](data/gs1m.csv)。[研究报告](docs/report.zh-CN.md)说明了数据范围和本地复权价格文件的使用方法。

- [组合统计](results/portfolio_summary.csv)和[汇总指标](results/summary.json)
- [有效前沿坐标](results/frontier.csv)和[现金配置表](results/cash_allocation.csv)
- [敏感性图](figures/sensitivity.png)和[情景网格](results/sensitivity.csv)
- [每十个百分点的配置网格与舍入核对](results/weight_grid.csv)
- [来源比对](results/source-comparison.csv) · [重算代码](verify_sources.py) · [数据与文献](docs/report.zh-CN.md)

重建结果表后，运行 `python tools/render_overview.py` 更新导读图。
