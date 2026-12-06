# 团队协作流程

这份文档是操作手册。第一次加入按第 2 节配置，之后每次任务按第 4 节循环即可。

## 0. 先记住三条红线

1. **原始数据、受限资料、个人信息默认不进 Git。** 唯一例外是 `data/knowledge-base/` 中经确认保留、并在 `data/README.md` 登记的附件；其他数据走 `data/local/` + 受控网盘，见 [data-policy.md](data-policy.md)。
2. **密钥、Token、密码、带账号的配置文件不进 Git。** `.gitignore` 不是保险箱，提交前必须看 `git diff --cached`。
3. **`main` 只通过 Pull Request 合并。** 不直接 `git push origin main`，不 force-push `main`。

## 1. 角色与权限

| 角色 | 职责 |
|---|---|
| 仓库所有者 | 邀请 Collaborator、配置分支保护、处理权限与敏感内容事故、最终合并 |
| 数据负责人 | 确认数据来源/许可/是否含个人信息，维护 `data/README.md` 与数据字典 |
| 任务负责人 | 开 Issue、建分支、完成代码/文档、发起 PR、保证结果可复现 |
| 评审人 | 由另一名队友担任；检查范围、正确性、复现、数据与安全红线 |

小团队可以一人多角色，但**PR 的作者不能自己批准自己**。如果确实只有一个人，至少在 PR 中写清自检结果，并请所有者在合并前复核。

## 2. 一次性配置

### 2.1 安装工具

- Git 2.30+
- Python 3.11+（运行检查和后续脚本）
- 可选：GitHub CLI `gh`，用于创建/查看 PR
- 可选：VS Code、RStudio、MATLAB 等按任务需要安装

### 2.2 配置 Git 身份

```bash
git config --global user.name "你的名字"
git config --global user.email "你的 GitHub 邮箱"
```

建议使用 GitHub 提供的 noreply 邮箱，避免把私人邮箱写进公开提交历史：

```text
GitHub → Settings → Emails → Keep my email addresses private
```

### 2.3 克隆仓库

```bash
git clone https://github.com/A2020-hub/Urban-Railway-Mathematical-Predicting-Model.git
cd Urban-Railway-Mathematical-Predicting-Model
```

如果使用 SSH：

```bash
git clone git@github.com:A2020-hub/Urban-Railway-Mathematical-Predicting-Model.git
```

### 2.4 启用本地提交检查

仓库把钩子放在 `.githooks/`，克隆后需要手动启用一次：

```bash
git config core.hooksPath .githooks
git config --get core.hooksPath
```

期望输出 `.githooks`。之后每次 `git commit` 会自动运行 `code/tools/check_repo.py --staged`，拦截未批准的数据文件、超大文件和疑似密钥。

如果钩子没有运行，检查：

```bash
git config --get core.hooksPath
ls -l .githooks/pre-commit
```

### 2.5 数据在哪里

已确认保留的附件随仓库提供，按 `附件1`–`附件4` 放在 `data/knowledge-base/`，可直接按 [`data/README.md`](../data/README.md) 核对 SHA-256。

`data/local/` 不会随 `git clone` 下载，需要时创建：

```bash
mkdir -p data/local/incoming data/local/working data/local/exports
# 未确认/临时附件放 data/local/incoming/，不要提交
```

新增附件是否进入 `data/knowledge-base/`，按 [data-policy.md](data-policy.md) 的审核流程决定。

### 2.6 可选：登录 GitHub CLI

```bash
gh auth login
gh auth status
```

### 2.7 还没拿到写权限：fork + PR

如果所有者还没把你加成 Collaborator，不要直接等权限；可以先 fork，走同样的 PR 流程：

1. 在仓库页面点 **Fork**，得到 `https://github.com/<你的账号>/Urban-Railway-Mathematical-Predicting-Model`。
2. 克隆自己的 fork，并把原仓库加为 `upstream`：

```bash
git clone https://github.com/<你的账号>/Urban-Railway-Mathematical-Predicting-Model.git
cd Urban-Railway-Mathematical-Predicting-Model
git remote add upstream https://github.com/A2020-hub/Urban-Railway-Mathematical-Predicting-Model.git
git fetch upstream
```

3. 从 `upstream/main` 建分支，不要从自己 fork 的旧 `main` 建：

```bash
git switch -c feature/your-task upstream/main
```

4. 提交后推送到自己的 fork：

```bash
git push -u origin HEAD
```

5. 在 GitHub 开 PR 时，base 选 `A2020-hub/...` 的 `main`，head 选 `<你的账号>:feature/your-task`。
6. 同步上游：

```bash
git fetch upstream
git switch main
git merge --ff-only upstream/main
git switch feature/your-task
git rebase upstream/main
git push --force-with-lease
```

被加为 Collaborator 后，建议把 `origin` 改成原仓库（或新加一个 remote），避免长期维护两个会分叉的 `main`。无论用哪种方式，分支、提交、PR、评审、Squash merge 的规则都一样。

## 3. 一张图看懂日常循环

```mermaid
flowchart LR
    A[Issue：任务/完成条件] --> B[同步 main]
    B --> C[建任务分支]
    C --> D[小步修改 + 本地检查]
    D --> E[git add / commit]
    E --> F[push 分支]
    F --> G[开 PR + CI]
    G --> H{评审}
    H -- 需要修改 --> D
    H -- 通过 --> I[Squash merge]
    I --> J[删除分支]
    J --> B
```

核心原则：**一个 Issue 一个分支，一个小 PR，一次评审，一次 squash 合并。**

## 4. 每次任务的完整循环

### 第 1 步：同步 `main`

```bash
git switch main
git pull --ff-only
```

`--ff-only` 保证不会在本地产生一个莫名其妙的合并提交。如果失败，说明本地 `main` 有未推送的提交，先确认原因，不要直接 `git pull` 了事。

### 第 2 步：认领或创建 Issue

在 GitHub Issues 里选择任务模板，写清：

- 目标：要解决什么问题
- 完成条件：可验证的交付物（脚本、表、图、论文段落）
- 负责人和截止时间
- 需要的数据、权限、依赖
- 是否涉及受限资料

一个 Issue 只做一件事。任务变大就拆成子 Issue。

### 第 3 步：从最新 `main` 建分支

```bash
git switch -c feature/daily-forecast
```

命名规则：

| 前缀 | 用途 | 例子 |
|---|---|---|
| `feature/` | 新功能、新模型、新分析 | `feature/daily-forecast` |
| `fix/` | 修 bug、修错误数字 | `fix/panel-join` |
| `docs/` | 文档、数据字典、决策记录 | `docs/data-rules` |
| `chore/` | 仓库维护、依赖、CI、目录整理 | `chore/repo-structure` |

分支名用小写英文和连字符，不用中文、空格或姓名。分支生命周期尽量不超过 3 天；大了就拆。

### 第 4 步：小步修改

- 先改代码/文档，再跑一次，确认输出。
- 输入输出用相对路径或命令行参数，不写死 `F:\...`、`/Users/...`。
- 随机过程固定种子。
- 改了数据口径，同步更新 `docs/data-dictionary.md` 或 `docs/decisions/`。
- 不把 `data/local/`、`results/` 里的临时文件、缓存、日志一起提交。

### 第 5 步：提交前自检

```bash
git status
git diff
git diff --stat
```

重点看：

- 有没有 `data/local/` 或 `data/knowledge-base/` 中未登记的文件被误加？
- 有没有 `.env`、Token、密码、私人路径？
- 有没有把调试输出、临时文件、大文件带进来？
- 改动是否只涉及这个 Issue？

### 第 6 步：只暂存本次任务的文件

```bash
git add code/01_prepare/build_panel.py docs/data-dictionary.md
git diff --cached
```

不推荐 `git add .`。如果只想暂存文件的一部分，用：

```bash
git add -p
```

**绝对不要**对未登记的数据文件使用 `git add -f`；`data/knowledge-base/` 的例外也必须先经数据负责人和所有者确认，并在 `data/README.md` 登记。

### 第 7 步：提交

```bash
git commit -m "feat: add daily forecast baseline"
```

钩子会运行检查。被拦截时先修问题，不要习惯性 `--no-verify`。只有确认是误报，才可以在说明原因后跳过，并且**永远不能**用跳过的方式提交数据或密钥。

提交信息用 Conventional Commits：

```text
feat: 新增日客流预测基线
fix: 修正城市-月份面板的连接键
docs: 补充缺失值处理口径
refactor: 拆分数据清洗与特征工程
test: 增加面板行数校验
chore: 更新依赖与目录说明
```

第一行不超过 72 个字符；正文写“为什么”，不要逐行复述 diff。

一个提交只做一件逻辑上的事。修完 bug 顺手格式化整个文件，会让评审很难看。

### 第 8 步：推送分支

```bash
git push -u origin HEAD
```

第一次推送会建立 upstream；以后直接 `git push`。

### 第 9 步：创建 Pull Request

网页方式：GitHub 仓库页 → **Pull requests** → **New pull request** → 选择你的分支 → 填模板。

命令行方式：

```bash
gh pr create --draft --fill
```

PR 标题和提交信息同风格。PR 描述至少写清：

- 改了什么、为什么改
- 关联 Issue：`Closes #12`
- 运行命令与验证结果
- 数据/安全影响
- 还没解决的问题

未完成时用 Draft PR，早开 Draft 可以让队友提前看到方向，避免白做。

### 第 10 步：等 CI 和评审

```bash
gh pr checks --watch
```

当前 CI 会运行 `repo-guard`：检查未批准的数据文件、超大文件、疑似密钥和 Python 语法。失败时先在本地复现：

```bash
python code/tools/check_repo.py --all
```

评审人重点看：

- [ ] 改动是否只做 Issue 里的事
- [ ] 代码能否按说明跑通，路径/种子/依赖是否写清
- [ ] 数字是否能追溯到运行产物
- [ ] 是否混入未批准的原始数据、受限资料、个人信息、密钥
- [ ] 是否更新了数据字典/决策记录
- [ ] 是否引入超大文件或生成物

作者根据评论继续提交即可，不要在评审期间随意 force-push；确需 rebase 时先评论说明。

### 第 11 步：合并

评审通过、CI 通过后，使用 **Squash and merge**：

- 一个 PR 压成一个提交，`main` 历史保持线性。
- 合并后删除远程分支。
- 合并提交信息用 PR 标题，必要时补一句摘要。

不要用“Merge commit”把十几个 WIP 提交带进 `main`；也不要在网页上直接编辑 `main` 来绕过 PR。

### 第 12 步：回到 `main`，清理本地

```bash
git switch main
git pull --ff-only
git fetch --prune
git branch -d feature/daily-forecast
```

如果本地分支还没合并但确定不要了，才用 `git branch -D`。

## 5. 分支、提交与 PR 的粒度

| 项目 | 建议 |
|---|---|
| 分支生命周期 | 1–3 天；超过一周就拆分 |
| 单个 PR 改动 | 尽量 < 400 行；文档/数据口径变更可更小 |
| 提交 | 一个逻辑变更一个提交；WIP 提交合并前 squash |
| PR | 一个 Issue 一个 PR；不混入无关格式化 |
| 评审 | 至少 1 名非作者；涉及数据/论文结论时加数据负责人 |

## 6. 处理冲突与 rebase

当 `main` 已经前进，而你的分支落后：

```bash
git switch main
git pull --ff-only
git switch feature/daily-forecast
git rebase main
```

如果有冲突：

```bash
# 手工编辑冲突文件，保留正确内容
git add <解决后的文件>
git rebase --continue
```

放弃这次 rebase：

```bash
git rebase --abort
```

rebase 后推送自己的任务分支：

```bash
git push --force-with-lease
```

规则：

- `--force-with-lease` 只用于**自己的任务分支**。
- 永远不要 force-push `main`，除非是在执行第 8 节的历史清理，并且已经通知所有队友。
- 评审后尽量用新提交回应评论；必须改写历史时先在 PR 里说明。

## 7. 数据协作

完整规则见 [data-policy.md](data-policy.md)，这里只列操作要点。

### 7.1 数据放在哪里

```text
data/knowledge-base/附件N/  # 已确认保留、随仓库跟踪的附件
data/local/incoming/     # 未确认/临时收到的附件，只读
data/local/working/      # 清洗、插补、特征工程中间产物
data/local/exports/      # 准备发布/写入论文的导出结果
```

`data/knowledge-base/` 随 `git clone` 下载，新增文件必须在 `data/README.md` 登记；`data/local/` 整体被忽略。

### 7.2 代码怎么读数据

推荐显式参数，不要写死路径：

```bash
python code/01_prepare/build_panel.py \
  --data-dir data/knowledge-base/附件1 \
  --out data/local/working/panel.csv
```

也可以让脚本分别接收已跟踪附件和本地工作目录：

```bash
python code/01_prepare/build_panel.py \
  --data-dir data/knowledge-base \
  --work-dir data/local/working
```

不要写：

```python
pd.read_csv(r"F:\我的文件\比赛\附件1.csv")   # 错误：私人路径、无法复现
```

### 7.3 数据字典与口径

- 新增字段、改单位、改缺失值规则，必须更新 `docs/data-dictionary.md`。
- 会影响论文结论的规则（缺失插补、异常值、训练/验证切分）写入 `docs/decisions/`。
- 保留“原始观测 / 清洗后 / 特征用”的区别，不把未知缺失原因写成已证实事实。

### 7.4 共享数据

- 通过团队认可的受控网盘/私有仓库共享，最小权限，必要时设有效期。
- 不在公开 Issue、PR、README 里放私人网盘链接、提取码、数据库密码。
- 数据负责人维护 `data/README.md` 的来源、许可、校验和。

### 7.5 什么能进 Git

| 内容 | 能否进 Git |
|---|---|
| 代码、测试、配置模板（无密钥） | ✅ |
| 方法说明、数据字典、决策记录 | ✅ |
| 论文源稿、获准公开的图 | ✅ |
| 聚合后的、获准公开的小结果表 | ✅（放 `results/`，需评审） |
| `data/knowledge-base/` 中已登记的附件 | ✅（受控例外，需授权/清单/大小检查） |
| 未登记的原始/清洗后的行级数据 | ❌ |
| 受限资料、个人信息 | ❌ |
| 密钥、Token、密码、`.env` | ❌ |
| 未批准的大压缩包、模型权重、缓存 | ❌（除非走 Release/LFS 并获批） |

## 8. 大文件与敏感内容

### 8.1 大小阈值

| 大小 | 处理 |
|---|---|
| < 5 MB | 正常评审；数据文件仅限 `data/knowledge-base/` 中已登记的附件 |
| 5–20 MB | 默认拦截；必须说明理由，优先放 Release 或 LFS |
| > 20 MB | 不进 Git；用 GitHub Release、受控网盘或 Git LFS（需所有者批准） |
| > 100 MB | GitHub 直接拒绝；必须用 Release/LFS |

Git 一旦提交过大文件，它会永久留在 `.git` 历史里，让所有人的克隆变慢。**在提交前拦截，比事后清理便宜得多。** 当前 `附件1_完整清洗面板.zip` 约 4.98 MiB，刚好在 5 MiB 阈值内；替换成更大文件前先走 Release/LFS 评审。

### 8.2 确实需要版本管理的大二进制

例如论文最终 PDF、少量大幅图。经所有者同意后可选用 Git LFS：

```bash
git lfs install
git lfs track "paper/figures/*.png"
git add .gitattributes
git add paper/figures/your-figure.png
git commit -m "docs: add approved framework figure"
```

注意：

- 每个队友都要安装 Git LFS，否则拿到的是指针文件。
- GitHub Free 的 LFS 存储/流量有额度，团队要约定谁清理、何时归档。
- **LFS 不是未确认数据的避风港**；受限数据仍然不能进仓库，`data/knowledge-base/` 中已登记的附件是唯一例外。

### 8.3 密钥泄露

如果只是本地改了还没提交：

```bash
git restore .env
```

如果已经提交但还没推送：

```bash
git reset --soft HEAD~1
git restore --staged .env
# 删除或改为 .env.example，再重新提交
```

如果已经推送：

1. **先撤销/轮换密钥**，不要先纠结 Git 历史。泄露的 Token 应当视为已失效。
2. 从当前版本删除文件，提交 PR。
3. 评估是否需要清理历史（见 8.5）。
4. 通知所有者和队友；检查 GitHub Secret Scanning/安全告警。
5. 复盘：为什么会进 Git，钩子/评审哪一步失效。

### 8.4 数据误提交

1. 停止合并，先判断数据是否受限、是否含个人信息、是否已公开。
2. 如果是**未登记**的数据：从当前版本移除，更新 `data/README.md` 与 `.gitignore`；如果团队决定保留，按 `data-policy.md` 移到 `data/knowledge-base/` 并登记。
3. 如果数据敏感或授权不明，按 8.5 清理历史；仅删除当前文件不够。
4. 通知数据负责人和所有者；公开仓库还要评估是否需要联系 GitHub 支持清理缓存视图。
5. 记住：**已经公开过的内容要假设已被下载**，清理历史只能降低后续暴露。

### 8.5 历史清理（高风险，需所有者执行）

适用场景：敏感数据/密钥已经进入历史，且确认必须从仓库历史中移除。

先备份：

```bash
git bundle create ../repo-backup-$(date +%Y%m%d-%H%M).bundle --all
```

安装 `git filter-repo`（需要 Python）：

```bash
pip install git-filter-repo
```

在**全新克隆**上操作，避免把当前工作区的未提交修改卷进去：

```bash
cd ..
git clone https://github.com/A2020-hub/Urban-Railway-Mathematical-Predicting-Model.git repo-clean
cd repo-clean

# 移除历史中根目录的 `附件*`，以及 data/knowledge-base 目录
git filter-repo --invert-paths --path-glob '附件*' --path 'data/knowledge-base'
```

如果只想移除部分文件，把 `--path` 换成明确的文件路径。清理后检查：

```bash
git log --oneline --all
git count-objects -vH
```

`filter-repo` 会移除 `origin` 远程，需要重新添加并拉取一次引用，`--force-with-lease` 才知道远端旧状态：

```bash
git remote add origin https://github.com/A2020-hub/Urban-Railway-Mathematical-Predicting-Model.git
git fetch origin
```

通知所有队友后，强制推送：

```bash
git push --force-with-lease origin main
```

注意：

- 这会改写所有提交哈希；队友必须重新克隆，不能简单 `git pull`。
- 公开仓库的旧提交可能已被 fork、缓存或下载；清理历史不等于撤回泄露。
- 如果只是普通大文件、不涉及敏感内容，优先用新提交删除 + Release 归档，避免高风险改写。

## 9. 论文与结果

### 9.1 `paper/`

- 论文源稿（LaTeX/Markdown）和获准公开的图。
- 图由 `code/` 生成，不手工改数据后直接贴图。
- 最终 PDF 如超过 5 MB，优先放 GitHub Release，不在每次提交里反复存 PDF。

### 9.2 `results/`

只放**获准公开**的聚合结果。每个结果目录带一份说明：

```text
results/<task>/<YYYYMMDD>_<shortsha>/
├── README.md          # 运行命令、输入、输出、结论
├── metrics.csv        # 小体积聚合指标（需评审）
└── figures/
```

`README.md` 至少写：

- 运行命令与 commit
- 输入数据版本/SHA-256
- 随机种子
- 输出文件及校验和
- 已知限制

论文中的每个数字都应能追溯到某个 `results/` 产物或运行日志。**没有真正跑过的结果不能标成实测。**

## 10. 发布与里程碑

论文定稿、比赛提交或阶段性交付时打 tag：

```bash
git switch main
git pull --ff-only
git tag -a v0.1.0 -m "submission draft"
git push origin v0.1.0
```

GitHub Release 写清：

- 本版包含什么
- 如何复现
- 数据可用性声明（哪些数据不能公开、如何申请）
- 已知问题

Release 附件里不放受限数据、个人信息或密钥。

## 11. 常见问题

| 情况 | 处理 |
|---|---|
| `git push` 被拒绝（non-fast-forward） | 先 `git pull --rebase`；不要直接 `git push --force` 到共享分支 |
| 提交到了错误的分支 | 在新分支上 `git switch -c correct-branch`，再决定是否回退原分支；不要 reset 已推送的共享分支 |
| 想撤销最后一次提交但保留修改 | `git reset --soft HEAD~1` |
| 误暂存了数据/密钥 | `git restore --staged <file>`，把文件移出仓库或改成模板，再检查 `git diff --cached` |
| 钩子没运行 | `git config core.hooksPath .githooks` |
| CI 的 `repo-guard` 失败 | 本地运行 `python code/tools/check_repo.py --all`，按提示删除/移动文件 |
| 克隆后没有 `data/local/` | 正常；已确认附件在 `data/knowledge-base/`，本地工作目录按需创建 |
| Windows 换行符变化 | `.gitattributes` 已统一为 LF；不要全局设置奇怪的 `core.autocrlf` |
| 队友 force-push 了共享分支 | 先停手，确认对方意图；用 `git fetch` + `git reset --hard origin/<branch>` 前先备份本地提交 |
| 论文数字和代码对不上 | 以 `results/` 的运行产物为准，补运行记录；不要手改数字 |

## 12. 一页速查卡

```bash
# 同步
git switch main
git pull --ff-only

# 开任务
git switch -c feature/your-task

# 本地检查
python code/tools/check_repo.py --all

# 只暂存本次文件
git add code/your_script.py docs/your_note.md
git diff --cached

# 提交与推送
git commit -m "feat: describe the change"
git push -u origin HEAD

# 开 PR、看 CI
gh pr create --draft --fill
gh pr checks --watch

# 合并后清理
git switch main
git pull --ff-only
git fetch --prune
git branch -d feature/your-task
```

遇到不确定的情况，先在 Issue 里问，不要用 `git push --force` 或 `git add -f` 解决。
