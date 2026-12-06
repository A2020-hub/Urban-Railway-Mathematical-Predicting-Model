# 建模流程与检验

| 文件 | 用途 | 来源 |
|---|---|---|
| `modeling-process.md` | 建模的基本流程、问题分析、模型建立与求解 | ashuiGordon（MIT） |
| `model-evaluation.md` | 模型评估、偏差-方差、交叉验证、指标选择 | ashuiGordon（MIT） |
| `ai-modeling-workflow.md` | AI 辅助建模的 7 个阶段与人机协作边界 | ashuiGordon（MIT） |
| `forecasting_validation_notes.md` | 预测验收：基线、误差指标、时间序列交叉验证 | 团队自写，整理自 FPP3 第 5 章 |
| `full-process.md` | 团队《全流程.docx》的 Markdown 转换，便于检索 | 团队自有 |
| `full-process.docx` | 团队《全流程.docx》原始文件 | 团队自有 |

## 怎么用

- 赛题分析、分工：先看 `full-process.md` + `modeling-process.md`。
- 预测验收：先看 `forecasting_validation_notes.md`，在看到结果前定基线和通过规则。
- 分类/聚类/评价：看 `model-evaluation.md`，注意防止数据泄漏。
- AI 协作：看 `ai-modeling-workflow.md`，AI 输出必须人工核实，不能当实测结果。

## 未上传的 PDF

《FPP3》章节 PDF 和 SIAM M3 Challenge 指南因体积/许可限制未上传；公开入口与原因见 [`../external-references.md`](../external-references.md)。`forecasting_validation_notes.md` 已覆盖本题需要的预测验收要点。

## 来源与许可

`modeling-process.md`、`model-evaluation.md`、`ai-modeling-workflow.md` 来自 [ashuiGordon/Mathematical-Modeling-Guide](https://github.com/ashuiGordon/Mathematical-Modeling-Guide)，上游 README 标注 MIT；许可见 [`../licenses/ashuiGordon-MIT.txt`](../licenses/ashuiGordon-MIT.txt)。
