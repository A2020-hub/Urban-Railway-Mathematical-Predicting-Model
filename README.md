# Ethon & Dawnlight

数学建模团队协作仓库：维护代码、方法与数据说明、论文源稿和可复现的结果。

> **本仓库是公开仓库。** 原始赛题附件默认不提交；只有 `data/attachments/` 中经团队确认保留、并在 `data/README.md` 登记过的附件例外。个人信息、API 密钥和本地配置仍然不能提交。

## 目录约定

| 目录 | 放什么 | Git 是否跟踪 |
|---|---|---|
| `code/` | 数据处理、特征、模型、评估与绘图脚本 | ✅ |
| `docs/` | 协作流程、数据政策、数据字典、决策记录 | ✅ |
| `paper/` | 论文源稿及获准公开的图表 | ✅ |
| `results/` | 获准公开的聚合结果与复现说明 | ✅ |
| `data/` | `attachments/` 放按附件编号分类的已确认附件；`local/` 放本地工作数据 | ✅ attachments + README；`local/` 忽略 |
| `.github/` | Issue/PR 模板、CI | ✅ |
| `.githooks/` | 本地提交检查钩子 | ✅ |

`data/attachments/` 随仓库提供，便于直接复现；`data/local/` 被 `.gitignore` 忽略，不随 `git clone` 下载。数据清单、分类、来源和 SHA-256 见 [`data/README.md`](data/README.md)。

## 当前状态

- 目录骨架和协作规范已建立。
- 8 个附件已按 `附件1`–`附件4` 分类到 `data/attachments/`，**内容保留，没有删除**；`data/local/` 用于未确认或工作数据。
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

已确认附件随仓库提供，位于 `data/attachments/`，可按 [`data/README.md`](data/README.md) 核对校验和。未确认或临时数据放 `data/local/`，不进入 Git。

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

- 原始/受限数据默认 **不进 Git**；唯一例外是 `data/attachments/` 中经确认保留、并在 README 登记的附件。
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
| [docs/decisions/0000-template.md](docs/decisions/0000-template.md) | 决策记录模板 |
| [docs/decisions/2026-12-06-attachments-classification.md](docs/decisions/2026-12-06-attachments-classification.md) | 附件按编号分类保留的决定、影响与回退方式 |
| [code/README.md](code/README.md) | 代码结构与运行约定 |
| [paper/README.md](paper/README.md) | 论文源稿与图表约定 |
| [results/README.md](results/README.md) | 结果目录与复现说明 |
| [CONTRIBUTING.md](CONTRIBUTING.md) | 团队协作规则速查 |

## 许可

当前未添加开源许可证。公开可读不等于授权任意复用；代码、数据和论文的权属与许可由团队确认后再决定。引用外部代码、数据或文档时保留来源与许可声明。
