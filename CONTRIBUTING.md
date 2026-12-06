# 团队协作约定

本文件是规则速查；带命令的完整教程见 [`docs/workflow.md`](docs/workflow.md)，数据细则见 [`docs/data-policy.md`](docs/data-policy.md)。

## 三条红线

1. 原始数据、受限资料、个人信息不进 Git。
2. 密钥、Token、密码、`.env` 不进 Git。
3. `main` 只通过 Pull Request 合并；不直接 push，不 force-push。

## 任务与分支

- 使用 GitHub Issues 记录任务、负责人、完成条件和待决策问题。
- 从最新 `main` 创建任务分支：
  - `feature/任务名`：新功能、新模型、新分析
  - `fix/任务名`：修 bug、修错误数字
  - `docs/任务名`：文档、数据字典、决策记录
  - `chore/任务名`：仓库维护、依赖、CI、目录整理
- 一个 Issue 一个分支；分支名用小写英文和连字符，不用中文、空格或姓名。
- 分支尽量在 1–3 天内完成；任务大就拆 Issue/PR。

## 提交

- 只暂存本次任务涉及的文件，提交前看 `git diff --cached`。
- 不推荐 `git add .`；禁止对数据文件使用 `git add -f`。
- 提交信息用 Conventional Commits：`feat:`、`fix:`、`docs:`、`refactor:`、`test:`、`chore:`。
- 第一行不超过 72 个字符；正文写“为什么”，不要逐行复述 diff。
- 一个提交做一件逻辑上的事；WIP 提交在合并前 squash。

## Pull Request 与评审

- 推送任务分支后创建 PR，至少写清：改了什么、为什么、运行命令、验证结果、数据/安全影响、尚存限制。
- 未完成用 Draft PR；关联 Issue 用 `Closes #12`。
- 合并前必须：
  - CI（`repo-guard`）通过；
  - 至少 1 名非作者评审通过；
  - 没有未解决的评论；
  - 没有数据/密钥/大文件混入。
- 评审人重点检查：范围、正确性、可复现性、数字可追溯、数据合规、文档同步。
- 合并方式：**Squash and merge**；合并后删除分支。
- 评审期间不要随意 force-push；必须 rebase 时先在 PR 说明。
- 当前团队约定未配置强制分支保护，建议所有者在 GitHub **Settings → Branches** 中启用：
  - Require a pull request before merging
  - Require approvals (1)
  - Require status checks (`repo-guard`)
  - Require conversation resolution
  - Block force pushes

## 数据与敏感内容

本仓库公开可见。提交前检查 `git status` 与 `git diff --cached`，只暂存明确准备公开的文件。

- 不提交 API Key、Token、密码、账号配置，或包含这些内容的日志、截图、Notebook 输出。
- 原始赛题、受限资料和队友个人信息不默认公开；发布前核实授权及比赛要求。
- 已确认保留的附件放 `data/knowledge-base/<附件编号>/`，并在 `data/README.md` 登记来源、授权、大小、SHA-256；未确认数据放 `data/local/`，不进入 Git。
- 未登记的行级数据、清洗面板、模型权重不提交；只提交获准公开的聚合结果或已登记附件。
- `.gitignore` 只是辅助：它不能保护已被跟踪的文件，也不覆盖所有敏感文件名；`data/knowledge-base/` 是显式例外，不要用 `git add -f` 绕过审核。
- 如密钥意外公开：**先撤销/轮换**，再处理当前版本和历史；只删除当前文件不足以消除风险。
- 如数据误提交：停止合并，判断级别与授权，按 [`docs/workflow.md`](docs/workflow.md) 第 8 节处理。

## 大文件

| 大小 | 规则 |
|---|---|
| < 5 MB | 正常评审，但必须是该进 Git 的内容 |
| 5–20 MB | 默认拦截；说明理由，优先 Release/LFS |
| > 20 MB | 不进 Git；用 Release、受控网盘或经批准的 LFS |
| > 100 MB | GitHub 拒绝；必须用 Release/LFS |

- 原始数据、模型权重、缓存、压缩包不进 Git。
- 论文 PDF/大图优先放 GitHub Release；确需版本管理再用 Git LFS，并先经所有者批准。
- 本地钩子会拦截 5 MB 以上文件；不要用 `--no-verify` 绕过。

## 建模与复现

- 保留原始观测、处理标记与数据口径的区别，不擅自把未知缺失原因当作已证实事实。
- 缺失、零值、异常、训练/验证切分等决定先讨论，结论写入 `docs/decisions/`，注明依据、决定与日期。
- 代码使用相对路径或命令行参数；记录依赖、随机种子、运行顺序及结果文件。
- 时序任务按时间留出或滚动验证，不把测试期数据用于训练或拟合预处理步骤。
- 论文中的数字应能追溯到 `results/` 的运行产物；未运行的示例不得标成实测。
- 结果目录带 `README.md`，写清命令、输入校验和、种子、输出和限制。

## 发布与版权

- 公开可读不等于授权任意复用。当前没有添加开源许可证，团队确认代码及资料权属后再决定许可方式。
- 引用外部代码、数据和文档时保留其来源与许可声明。
- Release 附件不放受限数据、个人信息或密钥。
- 论文定稿/比赛提交时打 tag（如 `v0.1.0`），写清复现方式和数据可用性声明。

## 违规处理

- 发现数据/密钥误提交：立即在 Issue 或私下通知所有者，不要先公开讨论细节。
- 故意绕过检查、force-push 共享分支、把受限数据传到公开仓库，所有者应暂停其合并权限并复盘。
- 事故复盘只针对流程，不公开个人敏感信息。
