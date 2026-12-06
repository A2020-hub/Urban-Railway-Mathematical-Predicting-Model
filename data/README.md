# 数据目录说明

`data/` 分两部分：

- `data/knowledge-base/`：**已确认保留、随 Git 跟踪的附件**，按赛题附件编号分类，便于队友直接复现。
- `data/local/`：本地工作数据，整体被 `.gitignore` 忽略，不进入 Git。

> 本仓库公开可见。附件保留在仓库中是为了团队复现，不代表已经确认可以对外再分发。赛题/数据提供方的公开授权仍待确认；若确认不允许公开，应迁移到私有存储并按 [`docs/workflow.md`](../docs/workflow.md) 第 8.5 节清理历史。

## 目录结构

```text
data/
├── README.md
├── knowledge-base/              # 被 Git 跟踪（已批准保留）
│   ├── 附件1/
│   │   ├── 附件1_城市统计.csv
│   │   ├── 附件1_数据质量报告.xlsx
│   │   └── 附件1_完整清洗面板.zip
│   ├── 附件2/
│   │   ├── 附件2_城市统计.csv
│   │   ├── 附件2_完整清洗面板.csv
│   │   └── 附件2_强度透视表.csv
│   ├── 附件3/
│   │   └── 附件3_运营信息.csv
│   └── 附件4/
│       └── 附件4_人口长表.csv
└── local/                       # 被忽略，不随 git clone 下载
    ├── incoming/                # 未确认/临时收到的附件
    ├── working/                 # 清洗、插补、特征工程中间产物
    └── exports/                 # 准备发布或交给论文使用的导出
```

## 已跟踪附件

| 路径 | 大小 | 说明 |
|---|---:|---|
| `knowledge-base/附件1/附件1_完整清洗面板.zip` | 5,217,298 B | 压缩包内为 `附件1_完整清洗面板.csv`，28,447,002 B，58 列，68,664 行数据 |
| `knowledge-base/附件2/附件2_完整清洗面板.csv` | 1,171,645 B | 城市-月面板，字段见文件表头 |
| `knowledge-base/附件1/附件1_数据质量报告.xlsx` | 33,441 B | 数据质量汇总、城市统计、里程/站点跃升、长缺失明细 |
| `knowledge-base/附件2/附件2_强度透视表.csv` | 19,448 B | 城市 × 年月的客运强度透视表 |
| `knowledge-base/附件4/附件4_人口长表.csv` | 7,782 B | 城市-年份人口长表 |
| `knowledge-base/附件3/附件3_运营信息.csv` | 6,203 B | 城市轨道交通始运营时间及依据 |
| `knowledge-base/附件2/附件2_城市统计.csv` | 5,318 B | 城市层面汇总指标 |
| `knowledge-base/附件1/附件1_城市统计.csv` | 4,406 B | 城市层面汇总指标 |

### SHA-256

```text
531d06c54ec84b554d16196be0aec114a21bff70018b25b8e0f9616bd93c165c  knowledge-base/附件1/附件1_完整清洗面板.zip
8bb054765054a1e2234eb36353b5df6f4e99a9fbc7d2aa85444693e4a5140287  knowledge-base/附件2/附件2_完整清洗面板.csv
a2d58f9615db5defc844dce90dcd785bcf5db70c863b77403300c4e4c8f89bf2  knowledge-base/附件1/附件1_数据质量报告.xlsx
9c9a9d043cae1944b6d5f50f67830baa479daabedcf93ba626fbff743610a1f2  knowledge-base/附件2/附件2_强度透视表.csv
a321a3294a42546f01a1599325aa091b90f3db17c07a03b4cc5012fbeff64fc1  knowledge-base/附件4/附件4_人口长表.csv
086cca3c9ced8f668d163db41993cd591d59aebff7ff493698ca53e4d2c3e5e1  knowledge-base/附件3/附件3_运营信息.csv
bc5c231720c4c43da710d65ea7fa159864999f871be9796168a7347a4ec3a225  knowledge-base/附件2/附件2_城市统计.csv
8037dcadac657d75fbda827e74eaf4e2f6d9d3641f9686fd46ba24cb98c3f794  knowledge-base/附件1/附件1_城市统计.csv
```

校验（在仓库根目录执行）：

```powershell
Get-ChildItem data/knowledge-base -Recurse -File | ForEach-Object {
    $hash = (Get-FileHash -Algorithm SHA256 -LiteralPath $_.FullName).Hash.ToLower()
    "{0}  {1}" -f $hash, $_.FullName.Substring((Resolve-Path 'data/knowledge-base').Path.Length + 1)
}
```

```bash
cd data/knowledge-base
sha256sum 附件1/附件1_完整清洗面板.zip
# 与上面的值比对
```

## 来源与授权

- 来源：团队成员上传的比赛/项目附件。
- 赛题、原始数据提供方、许可条款与公开权限：**待补充**。
- 这些文件已经在公开仓库的当前版本/历史中出现过；保留不等于授权再分发。确认授权前，不要再把附件、截图或大段摘录发到公开 Issue/PR/Release。
- 如确认不允许公开，正确做法是迁移到私有存储并按 [`docs/workflow.md`](../docs/workflow.md) 第 8.5 节清理历史，而不是只删当前文件。

## 新增或更新数据

1. 先开 Issue，说明数据用途、来源、许可、是否含个人信息，以及预计大小。
2. **未确认**的数据放 `data/local/incoming/`，不要提交；需要共享时走受控网盘。
3. **已确认保留**的附件放 `data/knowledge-base/<附件编号>/`，保持原文件名和只读状态。
4. 在 `data/README.md` 更新清单、SHA-256、来源与授权说明；必要时在 `docs/decisions/` 记录决定。
5. 清洗/派生结果写入 `data/local/working/`；只把获准公开的聚合结果放入 `results/`。
6. 提交前运行 `python code/tools/check_repo.py --all`，确认只有 `data/knowledge-base/` 下的已批准文件被跟踪。

## 重要提醒

- `.gitignore` 对 `data/knowledge-base/` 做了显式例外，其他 `data/` 路径仍然忽略；不要用 `git add -f` 绕过审核。
- 删除当前文件不会删除 Git 历史中的副本；历史清理是高风险管理操作，需所有者确认并通知所有队友。
- 大文件（>5 MB）优先用 Release/LFS；当前 zip 约 4.98 MiB，仍在 5 MiB 阈值内。
