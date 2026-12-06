# 附件移出版本库

- 日期：2026-12-06
- 状态：待所有者确认
- 涉及：仓库根目录 8 个附件文件、`data/README.md`、`.gitignore`、repo-guard
- 提交：附件在 `488e325` 加入，`.gitignore` 在 `6e8ec7d` 已先行生效

## 背景

`.gitignore` 已经排除 `*.csv`、`*.xlsx`、`*.zip` 和 `data/**`，README 与 CONTRIBUTING 也都写「原始赛题附件、受限资料不默认公开」。但 `488e325` 的网页上传仍把 8 个附件直接写进版本库，合计约 6.2 MB，其中 `附件1_完整清洗面板.zip` 解开是 28.4 MB 的明细面板。

`.gitignore` 只拦截新的未跟踪文件，对已经进入索引的文件不起作用，所以这一步需要显式 `git rm --cached`，删除忽略规则并不能解决问题。

公开仓库长期挂着比赛附件有两个风险：一是赛题资料能否公开取决于比赛规则和发布权限，目前没有书面确认；二是大文件会永久留在历史对象里，之后每次克隆都要下载。

## 决定

1. 8 个附件从索引移除（`git rm --cached`），本地文件保留，仓库根目录不再出现附件。
2. 在 `data/README.md` 记录文件清单、规模、SHA-256 与口径提醒，数据改由团队渠道传递。
3. 不改写历史：`488e325` 仍可取出文件，代价是历史里仍有这份副本。是否彻底清除，由所有者决定后单独处理。
4. 增加 `code/tools/check_repo.py`、pre-commit 钩子和 CI，拦截数据文件、超大文件和疑似密钥；把附件固定在 `data/local/incoming/`，并在 `.gitignore` 中保留 `/附件*` 作为第二道防线。

## 影响

- 新克隆的仓库不再自带数据，需要按 `data/README.md` 找队友拿，并核对校验值。
- 工作区里已有的附件不受影响，仍留在本机 `data/local/incoming/` 下，只是不再被 Git 跟踪。
- 仓库工作树从约 6.2 MB 降到不足 100 KB；历史对象不变（打包后约 5.3 MiB）。
- 以后提交会先经过 repo-guard；数据/大文件/密钥在本地就会被拦截，CI 再检查一次。

## 恢复

单个文件：

```bash
mkdir -p data/local/incoming
git show 488e325:附件2_完整清洗面板.csv > data/local/incoming/附件2_完整清洗面板.csv
```

整体退回本次改动（仅限本地，未推送时）：

```bash
git reset --soft HEAD~1
git restore --staged .
```

如果确认附件必须公开，正确做法是发起一次明确的发布评审并把结论写进本文档，而不是用 `git add -f` 绕过 `.gitignore`。

## 相关文档

- [`docs/workflow.md`](../workflow.md) 第 8.5 节：历史清理
- [`docs/data-policy.md`](../data-policy.md)：数据分级与提交红线
- [`data/README.md`](../../data/README.md)：本地数据清单与 SHA-256
