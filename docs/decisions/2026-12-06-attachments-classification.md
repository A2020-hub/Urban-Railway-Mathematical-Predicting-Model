# 附件按编号分类保留

- 日期：2026-12-06
- 状态：已接受（公开授权待确认）
- 涉及：`data/knowledge-base/`、`data/README.md`、`.gitignore`、repo-guard
- 相关：PR #1、Issue #2
- 前情：附件最初由 `488e325` 直接上传到仓库根目录；`.gitignore` 在 `6e8ec7d` 已先行生效

## 背景

仓库根目录原本平铺了 8 个比赛附件，合计约 6.2 MB，其中 `附件1_完整清洗面板.zip` 解开是 28.4 MB 的明细面板。README 又写着“当前初始版本不包含比赛附件与原始数据”，文档与实际不一致。

团队的目标是**把附件按赛题编号分类整理，方便队友直接复现**，不是把附件从仓库里删掉。同时，仓库是公开的，赛题/数据提供方是否允许公开再分发还没有书面确认。

## 决定

1. 8 个附件全部保留，移动到 `data/knowledge-base/附件1/` 到 `data/knowledge-base/附件4/`，文件名不变。
2. `data/README.md` 记录每个文件的路径、大小、SHA-256、来源与授权状态；新增附件必须先登记。
3. `.gitignore` 对 `data/knowledge-base/` 做显式例外；`data/local/` 仍然整体忽略，用于未确认或工作数据。
4. repo-guard 只放行 `data/knowledge-base/` 下的已批准附件；其他位置的数据、超大文件和密钥仍然拦截。
5. 暂不改写历史：附件已在公开历史中，是否清理取决于授权结论。若确认不允许公开，按 `docs/workflow.md` 第 8.5 节迁移并清理历史。

## 影响

- 新克隆会包含这 8 个附件（约 6.2 MB），队友不需要再单独索取。
- 仓库仍保持公开；附件继续公开可见。这是“保留以复现”的代价，不是授权结论。
- 附件被移动后，代码/文档中的路径应使用 `data/knowledge-base/附件N/...`，不要继续引用根目录。
- 如果未来新增未确认的数据，仍放 `data/local/incoming/`，不要因为这次例外而绕过审核。

## 恢复 / 回退

如果团队后来决定不保留附件：

```bash
# 先确保本地有副本
mkdir -p data/local/incoming
cp -r data/knowledge-base/附件* data/local/incoming/

# 从索引移除，工作区文件保留
git rm -r --cached data/knowledge-base
```

然后更新 `data/README.md`、`.gitignore` 和 repo-guard 的例外，再按 `docs/workflow.md` 第 8.5 节评估历史清理。

如果只是本地误操作，未提交时：

```bash
git restore --staged data/knowledge-base
git restore data/knowledge-base
```

## 相关文档

- [`docs/workflow.md`](../workflow.md)：协作流程、历史清理、常见问题
- [`docs/data-policy.md`](../data-policy.md)：数据分级与提交红线
- [`data/README.md`](../../data/README.md)：附件清单与 SHA-256
