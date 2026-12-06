# 未上传的外部资料

本地知识库中有一些 PDF、压缩包和图片没有随仓库上传。原因包括体积、版权/许可限制，或它们本身是数据而不是知识文档。需要时请在本机打开，或通过团队受控存储获取。

## 1. 教材与指南 PDF

| 本地文件 | 大小 | 处理 | 原因 |
|---|---:|---|---|
| `建模流程/《Forecasting：Principles and Practice》基线方法-预测误差-时间序列交叉验证.pdf` | 6.7 MB | **未上传** | 官网免费阅读不等于授权镜像；仓库已有自写笔记 `modeling-workflow/forecasting_validation_notes.md` |
| `建模流程/siam-guidebook-final-press.pdf` | 1.6 MB | **未上传** | 版权页限制未经书面许可存入在线检索系统 |
| `模型选择/OIWiki中文算法百科-最短路.pdf` | 14.3 MB | **未上传** | 体积大；按 OI Wiki 站点许可，建议只引用相关小节 |
| `模型选择/OIWiki中文算法百科-图论.pdf` | 0.5 MB | **未上传** | 同上；可按需引用 |
| `模型选择/OIWiki中文算法百科-动态规划.pdf` | 0.7 MB | **未上传** | 同上；可按需引用 |

可替代的公开入口：

- FPP3：<https://otexts.com/fpp3/>
- SIAM M3 Challenge：<https://m3challenge.siam.org/wp-content/uploads/siam-guidebook-final-press.pdf>
- OI Wiki 最短路：<https://oi-wiki.org/graph/shortest-path/>
- OI Wiki 图论：<https://oi-wiki.org/graph/>
- OI Wiki 动态规划：<https://oi-wiki.org/dp/>

## 2. 数据压缩包

| 本地文件 | 大小 | 处理 | 说明 |
|---|---:|---|---|
| `数据预处理/cleaned_data(1).zip` | 5.53 MB | **未上传** | 派生数据，不是知识文档；交给 Python/数据目录 |
| `数据预处理/cleaned_data_conservative（保守清洗版）(1).zip` | 5.02 MB | **未上传** | 同上；是缺失值核查报告的输入版本 |

仓库不重复存放这些数据。已有 8 个附件在 `data/knowledge-base/`，说明见 [`data/README.md`](../../data/README.md)。如果团队需要把清洗面板也纳入版本管理，先按 `docs/data-policy.md` 做发布评审，再决定 Release/LFS/私有存储。

## 3. 论文参考图片

`论文参考/2023高教社杯...C题论文展示（C228）/` 下有 3 张带“中国大学生在线”水印的论文页图片，**未上传**。它们是第三方 C 题论文，仅适合本地参考写作结构；不要引用其方法或结论。说明见 [`paper-references.md`](paper-references.md)。

## 4. 为什么不在仓库里放“所有文件”

- 本仓库是公开仓库；第三方 PDF 的许可未必允许再分发。
- 单文件超过 5 MB 会触发 `repo-guard`，且会让所有队友的 clone 变慢。
- 数据文件应走 `data/` 的评审流程，不应混在知识文档里。

如果确认某份外部资料可以公开，请先开 Issue，附上来源与许可，再决定是否上传或放 Release。
