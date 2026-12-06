# 代码目录

`code/` 存放数据处理、特征工程、模型、评估和绘图脚本。代码应让别人在拿到合法数据后，按说明从头跑通。

## 建议结构

```text
code/
├── 01_prepare/       # 读取原始附件、清洗、生成面板
├── 02_features/      # 特征工程、时间/天气/日历变量
├── 03_models/        # 基线、模型、训练与预测
├── 04_evaluation/    # 指标、验证、误差分析
├── 05_figures/       # 论文/报告图表
├── tests/            # 轻量测试或数据校验
└── tools/            # 仓库工具（repo guard 等）
```

目录在加入首个文件时创建，不要求一次建全。

## 路径约定

输入输出用相对路径或命令行参数，不写死私人绝对路径：

```bash
python code/01_prepare/build_panel.py \
  --data-dir data/knowledge-base/附件1 \
  --out data/local/working/panel.csv
```

不要：

```python
pd.read_csv(r"F:\我的文件\比赛\附件1.csv")  # 无法复现，且可能泄露私人路径
```

## 运行约定

- 每个可交付脚本在文件头写：用途、输入、输出、依赖、运行示例。
- 随机过程固定种子，并允许 `--seed` 覆盖。
- 日志写到 `data/local/working/logs/` 或标准输出，不提交 `*.log`。
- 中间产物写 `data/local/working/`；获准公开的最终结果写 `results/`。
- 依赖出现时在仓库根目录维护 `requirements.txt`，固定版本；不要提交虚拟环境。
- Notebook 提交前清空输出，避免把数据、路径、截图或大体积结果带进 Git。

## 代码质量

- 函数尽量小，数据清洗与建模分开。
- 关键的数据口径（缺失、零值、异常、训练/验证切分）写成显式参数或常量，并在 `docs/decisions/` 记录。
- 读入后先校验行数、城市数、日期范围、重复键；校验失败要报错，不要静默跳过。
- 图表由脚本生成，不手工改数据后直接贴图。
- 不把 Token、密码、内网地址写进代码；用环境变量或本地 `.env`（不提交）。

## 测试与检查

提交前至少运行：

```bash
python code/tools/check_repo.py --all
```

如果改了数据管道，补一个最小的数据校验（行数、主键唯一、日期范围、缺失标记一致性）。测试放在 `code/tests/`，命令写进 PR。

## 相关文档

- [`docs/workflow.md`](../docs/workflow.md)：分支、PR、评审流程
- [`docs/data-policy.md`](../docs/data-policy.md)：数据与敏感内容规则
- [`docs/data-dictionary.md`](../docs/data-dictionary.md)：字段与口径
