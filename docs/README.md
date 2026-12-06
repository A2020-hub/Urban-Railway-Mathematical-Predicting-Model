# 文档索引

`docs/` 保存方法说明、数据字典、团队决策记录和协作规范。这里的内容应足够让新队友在不询问私聊记录的情况下完成一次任务。

| 文档 | 用途 |
|---|---|
| [workflow.md](workflow.md) | 从配置环境到合并 PR 的完整协作流程、分支/提交规范、历史清理与常见问题 |
| [data-policy.md](data-policy.md) | 数据分级、本地目录、提交红线、大文件、发布审核与事故处理 |
| [data-dictionary.md](data-dictionary.md) | 现有附件的数据集、粒度、关键字段、单位与口径陷阱 |
| [knowledge-base/README.md](knowledge-base/README.md) | 数学建模知识库总指导：赛题解读、建模流程、模型选择、数据预处理、问题 5 |
| [decisions/0000-template.md](decisions/0000-template.md) | 数据口径、方法或流程决策的记录模板（ADR） |
| [decisions/2026-12-06-attachments-classification.md](decisions/2026-12-06-attachments-classification.md) | 附件按编号分类保留的决定、影响与回退方式 |

## 知识库

`knowledge-base/` 是团队本地知识库的公开镜像，按题型和阶段组织：

- `problem-analysis/`：B 题硬性约束与排雷清单
- `modeling-workflow/`：建模流程、模型评估、AI 协作、预测验收、团队全流程
- `model-selection/`：评价、优化、分类聚类、预测、智能优化、Datawhale、scikit-opt
- `data-preprocessing/`：缺失/零值官方核查报告（已脱敏）
- `problem-5/`：第 5 问运营决策写作指南

大型 PDF、论文参考图片、派生数据 zip 未上传；来源、许可与排除原因见 [`knowledge-base/SOURCES.md`](knowledge-base/SOURCES.md)、[`knowledge-base/external-references.md`](knowledge-base/external-references.md)。

## 写文档的约定

- 一个主题一个文件，文件名用小写英文和连字符，例如 `feature-engineering.md`。
- 开头写“结论/现状”，再写背景和细节；不要只贴聊天记录。
- 数据口径、缺失值处理、模型选择等会影响论文结论的决定，必须落到 `docs/decisions/`，并注明日期、参与者和依据。
- 引用外部资料时保留来源链接、访问日期和许可信息。
- 不把原始数据、受限资料、个人信息、密钥或私人路径写进文档。
