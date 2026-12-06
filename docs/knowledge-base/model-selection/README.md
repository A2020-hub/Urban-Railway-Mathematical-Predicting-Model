# 模型选择资料

本目录按**题型**组织，不按算法热度组织。先确定这一问要交什么，再进入对应目录。

## 目录

| 目录 | 内容 | 适用任务 |
|---|---|---|
| `chapter03/` | 9 篇评价模型：AHP、TOPSIS、DEA、模糊评价、灰色评价、PCA、BP 评价、组合评价 | 排名、综合评价、权重 |
| `chapter04/` | 29 篇优化模型：线性/整数/非线性/多目标规划、动态规划、图与网络、TSP/VRP、指派、调度、马氏链等 | 排班、分配、路径、调度、方案优化 |
| `chapter05/` | 19 篇分类与聚类：判别分析、K-means、层次聚类、模糊聚类、SVM、决策树、随机森林、集成学习 | 分类、聚类、城市分组 |
| `chapter06/` | 24 篇预测模型：回归、ARIMA、指数平滑、季节分解、状态空间、灰色预测、LSTM、组合预测 | 客流预测、月度强度预测 |
| `chapter07/` | 8 篇智能优化：遗传、粒子群、模拟退火、蚁群、人工蜂群、差分进化、混合算法 | 复杂优化的近似求解 |
| `datawhale/` | Datawhale《数学建模导论》4 章：评价、时间序列、规划、进化计算 | 交叉核对变量、约束与实现 |
| `scikit-opt/` | scikit-opt 中文文档 7 篇 + MIT LICENSE | GA/PSO/SA 等 API 与参数 |

## 使用顺序

1. 先读 `problem-analysis/B题_赛题硬性约束与排雷清单.md`，确认口径和红线。
2. 按题型进入 `chapter03`–`chapter07`，写出变量、目标、约束、基线。
3. 需要实现时再查 `scikit-opt/` 或 Datawhale 对应章节；知识库里的代码是参考，不是执行凭证。
4. 运行结果、随机种子、数据版本和错误日志必须回到 `results/` 记录。

## 来源与许可

- `chapter03`–`chapter07` 来自 [ashuiGordon/Mathematical-Modeling-Guide](https://github.com/ashuiGordon/Mathematical-Modeling-Guide)，上游 README 标注 MIT；许可见 [`../licenses/ashuiGordon-MIT.txt`](../licenses/ashuiGordon-MIT.txt)。
- Datawhale 4 章采用 CC BY-NC-SA 4.0；许可见 [`../licenses/Datawhale-CC-BY-NC-SA-4.0.txt`](../licenses/Datawhale-CC-BY-NC-SA-4.0.txt)。
- scikit-opt 文档为 MIT，`LICENSE` 已随附。
- OI Wiki 三个 PDF 体积大且需按站点许可引用，未上传；入口见 [`../external-references.md`](../external-references.md)。
