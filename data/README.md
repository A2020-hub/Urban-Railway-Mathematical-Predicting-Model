# 数据目录说明

本目录**只跟踪本文件**。实际数据放在 `data/local/`，该目录被 `.gitignore` 忽略，不会进入 Git。

> 本仓库公开可见。原始赛题附件、受限资料、个人信息和密钥不得提交。授权状态确认前，本目录中的数据一律按“受限资料”管理。

## 本地目录约定

```text
data/
├── README.md              # 唯一被 Git 跟踪的文件
└── local/                 # 本地数据，整体被忽略
    ├── incoming/          # 收到的原始附件，只读，不修改
    ├── working/           # 清洗、插补、特征工程等中间产物
    └── exports/           # 准备发布或交给论文使用的导出结果
```

`data/local/` 不会随 `git clone` 下载。新队友需要向数据负责人索取附件，并按下面的清单核对后再放入 `incoming/`。

## 当前本地附件

这些文件目前位于 `data/local/incoming/`，**不在 Git 中**。

| 文件 | 大小 | 说明 |
|---|---:|---|
| `附件1_完整清洗面板.zip` | 5,217,298 B | 压缩包内为 `附件1_完整清洗面板.csv`，28,447,002 B，58 列，68,664 行数据 |
| `附件2_完整清洗面板.csv` | 1,171,645 B | 城市-月面板，字段见文件表头 |
| `附件1_数据质量报告.xlsx` | 33,441 B | 数据质量汇总、城市统计、里程/站点跃升、长缺失明细 |
| `附件2_强度透视表.csv` | 19,448 B | 城市 × 年月的客运强度透视表 |
| `附件4_人口长表.csv` | 7,782 B | 城市-年份人口长表 |
| `附件3_运营信息.csv` | 6,203 B | 城市轨道交通始运营时间及依据 |
| `附件2_城市统计.csv` | 5,318 B | 城市层面汇总指标 |
| `附件1_城市统计.csv` | 4,406 B | 城市层面汇总指标 |

### SHA-256

```text
531d06c54ec84b554d16196be0aec114a21bff70018b25b8e0f9616bd93c165c  附件1_完整清洗面板.zip
8bb054765054a1e2234eb36353b5df6f4e99a9fbc7d2aa85444693e4a5140287  附件2_完整清洗面板.csv
a2d58f9615db5defc844dce90dcd785bcf5db70c863b77403300c4e4c8f89bf2  附件1_数据质量报告.xlsx
9c9a9d043cae1944b6d5f50f67830baa479daabedcf93ba626fbff743610a1f2  附件2_强度透视表.csv
a321a3294a42546f01a1599325aa091b90f3db17c07a03b4cc5012fbeff64fc1  附件4_人口长表.csv
086cca3c9ced8f668d163db41993cd591d59aebff7ff493698ca53e4d2c3e5e1  附件3_运营信息.csv
bc5c231720c4c43da710d65ea7fa159864999f871be9796168a7347a4ec3a225  附件2_城市统计.csv
8037dcadac657d75fbda827e74eaf4e2f6d9d3641f9686fd46ba24cb98c3f794  附件1_城市统计.csv
```

校验（在仓库根目录执行）：

```powershell
Get-ChildItem data/local/incoming -File | ForEach-Object {
    $hash = (Get-FileHash -Algorithm SHA256 -LiteralPath $_.FullName).Hash.ToLower()
    "{0}  {1}" -f $hash, $_.Name
}
```

```bash
cd data/local/incoming
# 如果数据负责人一并提供了 SHA256SUMS（本地文件，不提交）：
sha256sum -c SHA256SUMS

# 否则逐个计算并与上表比对：
sha256sum 附件1_完整清洗面板.zip
```

## 来源与授权

- 来源：团队成员上传的比赛/项目附件。
- 赛题、原始数据提供方、许可条款与公开权限：**待补充**。
- 在授权确认前，不得把这些文件、其截图或大段摘录提交到本仓库，也不得放入公开的 Issue、PR 或 Release。

## 新增或更新数据

1. 先开 Issue，说明数据用途、来源、许可、是否含个人信息，以及预计大小。
2. 由数据负责人确认后，把文件放入 `data/local/incoming/`，保持原文件名和只读状态。
3. 在 `data/README.md` 更新清单、SHA-256 和来源说明。
4. 清洗/派生结果写入 `data/local/working/`；只把**获准公开**的汇总结果放入 `results/`。
5. 提交前运行 `git status --short`，确认 `data/local/` 下没有任何文件出现在待提交列表。

## 重要提醒

`.gitignore` 只对**尚未被跟踪**的文件生效。如果数据文件已经被提交过，删除当前文件并不会删除历史中的副本；需要按 [`docs/workflow.md`](../docs/workflow.md) 的“历史清理”步骤处理。
