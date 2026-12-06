# Ethon & Dawnlight

数学建模团队协作仓库：用于维护代码、方法说明、论文源稿和可复现的结果说明。

本仓库为公开仓库，任何人都可以浏览。上传文件前请检查内容与发布权限；原始赛题附件、受限资料、个人信息、API 密钥和本地配置不应直接提交。

## 目录约定

```
code/      数据处理、模型与绘图脚本
docs/      方法说明、数据字典与团队决策记录
paper/     论文源稿及获准公开的图表
results/   获准公开的结果及复现说明
data/      本地数据目录，只提交说明文档
```

各目录的具体约定见其中的 `README.md`。数据文件不随仓库分发：附件放在本地 `data/`，文件清单、规模与校验值见 [data/README.md](data/README.md)，口径上的决定记在 [docs/decisions/](docs/decisions/)。

## 开始协作

1. 仓库所有者在 GitHub 的 **Settings → Collaborators → Add people** 中邀请队友。
2. 队友接受邀请后，使用仓库页面 **Code** 按钮中的 HTTPS 地址克隆仓库。还没拿到推送权限时，可以先 fork 本仓库，在个人分支上提交，再向本仓库发起 Pull Request。
3. 每个任务新建分支，例如 `feature/daily-forecast` 或 `docs/data-rules`。
4. 提交并推送任务分支，在 GitHub 创建 Pull Request，由另一名队友检查后合并到 `main`。
5. 开始下一项工作前，切换到 `main` 并拉取最新版本。

```bash
git switch main
git pull --ff-only
git switch -c feature/your-task
# 完成修改后，仅暂存本次任务涉及的文件
git add code/your_script.py
git commit -m "feat: describe the change"
git push -u origin feature/your-task
```

## 复现要求

脚本应使用相对路径或命令行参数指定输入与输出，注明依赖与运行顺序。论文中的数值必须来自真实运行结果；不明确的数据处理规则先在团队内讨论并记入 `docs/`。

详细约定见 [CONTRIBUTING.md](CONTRIBUTING.md)。
