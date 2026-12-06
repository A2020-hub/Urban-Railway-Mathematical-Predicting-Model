# 数据预处理资料

本目录只放**说明文档**，不重复存放数据。实际附件已经在 `data/knowledge-base/`，清单与 SHA-256 见 [`data/README.md`](../../../data/README.md)。

## 文件

| 文件 | 内容 | 来源 |
|---|---|---|
| `missing-zero-evidence-report.md` | 缺失日、零值日、停运期、开通前的官方证据核查与建模处理建议 | 团队自有，已脱敏 |

原始 `城市轨道交通客流缺失与零值原因官方核查报告(1).docx` 含私人本地路径，**未上传**；本目录的 Markdown 是脱敏版。

## 与本地知识库 `数据预处理/` 的对应

本地 `数据预处理/` 中的 8 个附件与仓库 `data/knowledge-base/` 内容一致，未重复上传：

| 本地文件 | 仓库位置 |
|---|---|
| `附件1_城市统计.csv` | `data/knowledge-base/附件1/附件1_城市统计.csv` |
| `附件1_数据质量报告.xlsx` | `data/knowledge-base/附件1/附件1_数据质量报告.xlsx` |
| `附件1_完整清洗面板.zip` | `data/knowledge-base/附件1/附件1_完整清洗面板.zip` |
| `附件2_城市统计.csv` | `data/knowledge-base/附件2/附件2_城市统计.csv` |
| `附件2_完整清洗面板.csv` | `data/knowledge-base/附件2/附件2_完整清洗面板.csv` |
| `附件2_强度透视表.csv` | `data/knowledge-base/附件2/附件2_强度透视表.csv` |
| `附件3_运营信息.csv` | `data/knowledge-base/附件3/附件3_运营信息.csv` |
| `附件4_人口长表.csv` | `data/knowledge-base/附件4/附件4_人口长表.csv` |

两个派生压缩包 `cleaned_data(1).zip`、`cleaned_data_conservative（保守清洗版）(1).zip` 是数据，不是知识文档，**未上传**；说明见 [`../external-references.md`](../external-references.md)。

## 使用顺序

1. 先读 `missing-zero-evidence-report.md`，区分“运营前未开通 / 疫情停运 / 暴雨停运 / 数据缺报 / 真实零值”。
2. 再读 `problem-analysis/B题_赛题硬性约束与排雷清单.md` 第 6、7 条，确认哪些可以插值、哪些必须保留。
3. 选择 `cleaned_data` 或 `cleaned_data_conservative` 版本后，再把处理规则写进 `docs/decisions/`。
4. 不要用未知原因直接插值；没有 7 星以上官方证据时标“原因待核”。
