# Ethon & Dawnlight · 城市轨道交通数学建模

团队在这里协作完成城市轨道交通赛题，维护数据口径、建模代码、实验结果和论文。第一次接手小问，先在下表找到要交付的结果，再打开对应资料。团队知识库的入口是 [`docs/knowledge-base/README.md`](docs/knowledge-base/README.md)（《00-数学建模知识库资料总指导》），可在 Dify 中按文档标题检索。

## 按小问找资料

| 我正在做什么 | 先读什么 | 本次交给队友什么 |
|---|---|---|
| 拆解赛题 | [赛题解读](docs/knowledge-base/problem-analysis/B题_赛题硬性约束与排雷清单.md)，再读[《全流程》](docs/knowledge-base/modeling-workflow/full-process.md) | 一张任务单，列出城市范围、时间粒度、交付格式和验收条件 |
| 问题 1 · 解释日客流影响因素 | [缺失/零值核查报告](docs/knowledge-base/data-preprocessing/missing-zero-evidence-report.md)；对照[附件 1 清单](data/README.md) | 缺失、停运、零值的处理依据，以及各因素的效应方向与量级 |
| 问题 2 · 预测 24 城 11 月逐日客流 | [模型选择/chapter06](docs/knowledge-base/model-selection/chapter06/) 和[预测检验笔记](docs/knowledge-base/modeling-workflow/forecasting_validation_notes.md)；结合[结果复现要求](results/README.md) | 同一起报日下候选模型与基线的分步误差，以及按城市名匹配的逐日预测表 |
| 问题 3 · 预测月度客运强度 | [附件 2 数据说明](data/README.md)、[赛题硬约束](docs/knowledge-base/problem-analysis/B题_赛题硬性约束与排雷清单.md)与[预测检验笔记](docs/knowledge-base/modeling-workflow/forecasting_validation_notes.md) | 从 55 城输入中按题意排除珠海，记录其余 54 城的强度口径、预测值和升降期判定依据 |
| 问题 4 · 城市分类 | [模型选择/chapter05](docs/knowledge-base/model-selection/chapter05/)；查[附件 2–4 字段说明](data/README.md)核对运营年限和人口年份 | 分类名单、各类客流特征、差异化运营建议 |
| 问题 5 · 运营情景与优化 | [《全流程》](docs/knowledge-base/modeling-workflow/full-process.md)的第 5 问、[模型选择/chapter04](docs/knowledge-base/model-selection/chapter04/)；需要近似求解时再查 [chapter07](docs/knowledge-base/model-selection/chapter07/) | 情景假设、可行基线、方案收益和逐条约束回代结果 |

**Dify 查询示例**　“问题 2 要预测 24 城 11 月逐日客流。怎样选季节朴素基线，并在相同起报日比较候选模型？”检索时带上任务、数据粒度和待解决的问题。引用检索命中的正文段落；运行模型时，把选定版本的数据交给计算脚本。

## 按阶段选 Skill

下表登记团队本地 **MathModelingAgent-CodexBundle** 中的 19 个 Skill。持有工具包的队友可在 `.agents/skills/` 下查看各目录的 `SKILL.md`，按其中 `name` 字段识别下列名称。仓库首页提供选用说明，工具包由团队另行分发。

| 何时用 | Skill 与用途 | 交接时看什么 |
|---|---|---|
| 刚收到题面、附件或任务中断后续做 | `mathflow` 定位阶段；`document-extraction` 提取文档和表格；`problem-analysis` 拆解事实、假设与问题 | 题面出处、字段、各小问交付物与待确认事项 |
| 要清洗面板或搜索候选方法 | `data-engine` 整理数据；`hmml-local-setup` 检查本地方法检索环境；`hmml-method-search` 搜索相关方法 | 清洗记录、候选方法的适用条件及来源 |
| 要把候选方案写成模型 | `mathematical-modeling` 定义变量和假设；`derivation-and-proof-checking` 核查推导；`research-planning` 安排实验 | 模型表达式、尚待验证的假设、对照组与评价指标 |
| 已能运行，需要判断结果是否可靠 | `numerical-experimentation` 组织可复现实验；`result-validation` 检查结果与敏感性；`self-audit-loop` 寻找反例与失效范围 | 可重跑的对照实验、异常样本以及结论成立的范围 |
| 要把结果交给论文执笔人 | `visualizer` 绘图；`report-writing` 整理实验证据；`paper-writer` 起草论文 | 图表与结果文件对应，正文数值可追溯 |
| 要按竞赛要求成稿、送审 | `cumcm-writing` 对应国内数模竞赛写作，`mcm-writing` 对应美赛写作；`paper-polish` 润色；`pre-submission-reviewer` 做提交前审查 | 以当届题面核对格式、附件、引用及 AI 使用说明 |

## 在 GitHub 上协作

1. **领任务。** 在 [Issues](https://github.com/A2020-hub/Urban-Railway-Mathematical-Predicting-Model/issues) 写清小问、负责人、输入版本、交付物和完成条件。例如“用相同起报日重跑问题 2 的候选模型与基线，交一张分步 MAE 对照表”。
2. **开分支。** 接受仓库邀请后克隆项目，从最新 `main` 建任务分支。资料整理可用 `docs/forecast-baseline`，实现可用 `feature/daily-forecast`。通过 fork 协作的队友向团队仓库的 `main` 提 PR。
3. **按产物归档。** 数据版本与 SHA-256 查[数据清单](data/README.md)；缺失值等口径的变更写入[团队决策记录](docs/README.md)；脚本按[代码约定](code/README.md)记录依赖、参数和运行顺序。每个[结果](results/README.md)标出输入版本、脚本、提交号及切分日期，[论文图表](paper/README.md)引用对应结果。
4. **提 PR 并请队友复核。** 关联 Issue，写明改动、复核方法和已知限制。资料 PR 请复核者按标题检索正文；Skill PR 附一个最小任务及预期输出；实验 PR 附运行命令与对照结果。另一名队友核对后合并。[完整贡献约定](CONTRIBUTING.md)

### 新增一份资料或一个 Skill

可直接把下面三行贴进 Issue 或 PR，让下一位队友知道什么时候用、怎么查、怎样判断它工作正常。

```text
名称与来源｜作者或维护者、原始链接或团队工具包、版本、许可或使用范围
适用任务｜小问、阶段、需要的输入、何时选用，以及已知限制
复核示例｜资料写一个检索问题和应命中的小节；Skill 写一个最小输入和可检查的输出
```

公开提交前核对资料的发布权限。已登记附件按编号保存在 `data/knowledge-base/`，待确认及临时工作数据放在 `data/local/`；第三方资料保留作者、来源与许可，授权范围不清楚时可先登记出处。提交前用 `git diff --cached` 确认暂存内容。

## 目录约定

| 目录 | 放什么 | Git 是否跟踪 |
|---|---|---|
| `code/` | 数据处理、特征、模型、评估与绘图脚本 | ✅ |
| `docs/` | 协作流程、数据政策、数据字典、决策记录 | ✅ |
| `paper/` | 论文源稿及获准公开的图表 | ✅ |
| `results/` | 获准公开的聚合结果与复现说明 | ✅ |
| `data/` | `knowledge-base/` 放按附件编号分类的已确认附件；`local/` 放本地工作数据 | ✅ knowledge-base + README；`local/` 忽略 |
| `.github/` | Issue/PR 模板、CI | ✅ |
| `.githooks/` | 本地提交检查钩子 | ✅ |

`data/knowledge-base/` 随仓库提供，便于直接复现；`data/local/` 被 `.gitignore` 忽略，不随 `git clone` 下载。数据清单、分类、来源和 SHA-256 见 [`data/README.md`](data/README.md)。

## 当前状态

- 目录骨架和协作规范已建立。
- 8 个附件已按 `附件1`–`附件4` 分类到 `data/knowledge-base/`，**内容保留，没有删除**；`data/local/` 用于未确认或工作数据。
- 本地数学建模知识库已导入 `docs/knowledge-base/`（赛题解读、建模流程、模型选择、数据预处理、问题 5）；大型 PDF、论文图片和派生数据未上传，原因见知识库索引。
- 附件仍随仓库跟踪（也在 Git 历史中）；公开授权待确认，若确认不允许公开，按 [`docs/workflow.md`](docs/workflow.md) 第 8.5 节处理。
- 提交时由 `code/tools/check_repo.py` 和 CI 拦截未批准的数据文件、超大文件和疑似密钥。
- 仓库尚未添加开源许可证；权属确认后再决定许可方式。

## 快速开始

```bash
git clone https://github.com/A2020-hub/Urban-Railway-Mathematical-Predicting-Model.git
cd Urban-Railway-Mathematical-Predicting-Model

# 启用本地提交检查（只需一次）
git config core.hooksPath .githooks

# 从最新 main 开任务分支
git switch main
git pull --ff-only
git switch -c feature/your-task
```

已确认附件随仓库提供，位于 `data/knowledge-base/`，可按 [`data/README.md`](data/README.md) 核对校验和。未确认或临时数据放 `data/local/`，不进入 Git。

如果还没有被加为 Collaborator，可以先 fork 再向本仓库发 PR；步骤见 [docs/workflow.md](docs/workflow.md) 第 2.7 节。

## 协作流程（简版）

1. **Issue**：写清目标、完成条件、负责人和数据/权限需求。
2. **分支**：从最新 `main` 建 `feature/`、`fix/`、`docs/` 或 `chore/` 分支。
3. **小步修改**：只改这个任务；路径用相对路径/参数，随机种子固定。
4. **提交**：只暂存本次文件，运行 `python code/tools/check_repo.py --all`，写 Conventional Commit。
5. **PR**：推送分支，开 PR，等 CI；由另一名队友评审后 **Squash merge**。
6. **同步**：回到 `main`，`git pull --ff-only`，删除已合并分支。

完整命令、冲突处理、评审清单和历史清理见 **[docs/workflow.md](docs/workflow.md)**。

## 数据与敏感内容

三条红线：

- 原始/受限数据默认 **不进 Git**；唯一例外是 `data/knowledge-base/` 中经确认保留、并在 README 登记的附件。
- 个人信息、密钥、Token、密码、`.env` **不进 Git**。
- `main` **只通过 PR 合并**，不直接 push，不 force-push。

详细分级、命名、共享、发布审核和事故处理见 **[docs/data-policy.md](docs/data-policy.md)**。字段与口径见 **[docs/data-dictionary.md](docs/data-dictionary.md)**。

## 复现要求

- 脚本用相对路径或命令行参数指定输入输出，不写死私人路径。
- 在文件头或 `code/README.md` 注明依赖、运行顺序、随机种子和输出位置。
- 论文中的数值必须来自真实运行结果；未运行的示例不能标成实测。
- 数据口径、缺失值处理、异常值、训练/验证切分等决定写入 `docs/decisions/`。
- 获准公开的结果放 `results/<task>/<日期>_<commit>/`，附运行命令和输入校验和。

## 文档索引

| 文档 | 内容 |
|---|---|
| [docs/workflow.md](docs/workflow.md) | 从环境配置到 PR 合并的完整协作流程 |
| [docs/data-policy.md](docs/data-policy.md) | 数据分级、提交红线、大文件、事故处理 |
| [docs/data-dictionary.md](docs/data-dictionary.md) | 现有附件的字段、单位与口径陷阱 |
| [docs/knowledge-base/README.md](docs/knowledge-base/README.md) | 数学建模知识库总指导：赛题解读、建模流程、模型选择、数据预处理、问题 5 |
| [docs/decisions/0000-template.md](docs/decisions/0000-template.md) | 决策记录模板 |
| [docs/decisions/2026-12-06-attachments-classification.md](docs/decisions/2026-12-06-attachments-classification.md) | 附件按编号分类保留的决定、影响与回退方式 |
| [code/README.md](code/README.md) | 代码结构与运行约定 |
| [paper/README.md](paper/README.md) | 论文源稿与图表约定 |
| [results/README.md](results/README.md) | 结果目录与复现说明 |
| [CONTRIBUTING.md](CONTRIBUTING.md) | 团队协作规则速查 |

## 许可

当前未添加开源许可证。公开可读不等于授权任意复用；代码、数据和论文的权属与许可由团队确认后再决定。引用外部代码、数据或文档时保留来源与许可声明。
