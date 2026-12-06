# 预测模型怎么验收：避免“拟合好＝预测准”

在时间序列预测中，最容易踩的坑莫过于：**在历史数据上拟合得天衣无缝，一到预测未来就惨不忍睹。** 

本篇笔记整理自《Forecasting: Principles and Practice》（简称 **FPP3**）第 5 章的核心方法论。我们将从**设定基线**、**选择指标**到**时间序列交叉验证**，梳理出一套严谨的预测模型验收逻辑，并结合 Python 的实现思路，帮你彻底避开“自欺欺人”的过拟合陷阱。

---

## 一、 选什么基线（Baseline）：模型好不好，先跟最简单的比

在构建复杂的机器学习模型或深度学习模型（如 ARIMA、Prophet、LSTM 等）之前，必须先建立**基线模型（Benchmark Methods）**。如果你的复杂模型连最简单的基线都打不过，那它就没有上线的价值。

FPP3 第 5 章介绍了几种经典的简单基线方法（[原文链接：基线方法](https://otexts.com/fpp3/toolbox.html#sec-simple-methods)）：

1. **平均法（Mean method）**
   - **逻辑**：所有未来值的预测等于历史数据的平均值。
   - **适用场景**：数据没有明显的趋势和季节性。
2. **朴素法（Naïve method）**
   - **逻辑**：所有未来值的预测等于**最后一个观测值**（即 $\hat{y}_{T+h|T} = y_T$）。
   - **适用场景**：适用于金融股票等具有随机游走（Random Walk）特征的数据。
3. **季节朴素法（Seasonal naïve method）**
   - **逻辑**：所有未来值的预测等于**最近一个同期观测值**（例如预测未来 3 个月，就用去年同期这 3 个月的数据）。
   - **适用场景**：**具有强季节性特征的数据**（如月度、季度零售额、旅游人数等）。如果要预测未来 3 个月，季节朴素基线就是最强有力的“守门员”。
4. **漂移法（Drift method）**
   - **逻辑**：允许预测值随时间呈现线性增长或下降，趋势由历史数据的首尾两点决定。
   - **适用场景**：有明显单调趋势的数据。

---

## 二、 用什么指标比较（Accuracy Metrics）：如何科学评估误差

评估预测误差时，不能只看训练集（Training set）上的表现（Residuals），因为那只是“回忆过去”，必须在测试集（Test set）或通过滚动验证来评估“面向未来”的能力（[原文链接：预测误差](https://otexts.com/fpp3/toolbox.html#sec-accuracy)）。

常用的误差指标包括：

1. **绝对误差与平方误差**
   - **MAE（Mean Absolute Error, 平均绝对误差）**：直观好解释，对异常值不敏感。
   - **RMSE（Root Mean Squared Error, 均方根误差）**：对大误差惩罚更重，惩罚极端偏差。
2. **百分比误差**
   - **MAPE（Mean Absolute Percentage Error）**：直观（百分比），但如果实际值接近 0 会导致分母爆炸或无意义。
3. **FPP3 强烈推荐：MASE（Mean Absolute Scaled Error, 平均绝对比例误差）**
   - **逻辑**：将模型的 MAE 与**简单季节朴素基线**的 MAE 进行对比。
   - **意义**：如果 $\text{MASE} < 1$说明你的模型比基线好；如果 $\text{MASE} > 1$说明你的模型还不如直接用去年的同期数据。它解决了不同量纲序列无法横向比较的问题。

---

## 三、 怎样按时间滚动验证（Time Series Cross-Validation）：严防偷看未来

传统机器学习常用的 K-Fold 交叉验证会打乱数据顺序，这在时间序列中是**致命的**——因为它会导致“用未来预测过去”（Data Leakage / 信息泄露）。

时间序列必须采用**时间序列交叉验证（Time Series Cross-Validation）**，又称**滚动预测原点法（Rolling forecast origin）**（[原文链接：时间序列交叉验证](https://otexts.com/fpp3/toolbox.html#sec-tscv)）。

### 1. 核心原理
- 初始时，用一小段历史数据训练模型，预测接下来的 $h$ 期。
- 随后，将时间窗口向后滚动一步（或多步），把新露出的真实数据加入训练集，重新训练并预测未来 $h$ 期。
- 重复此过程，直到用完所有数据。
- 最终的评估误差是所有滚动窗口测试误差的平均值。

### 2. Python 验证逻辑实现思路

虽然书中示例采用 R 语言（如 `tsibble` 和 `fable` 包中的 `stretch_tsibble()`），但在 Python 中，我们可以通过 `scikit-learn` 的 `TimeSeriesSplit` 或手写循环来实现这一逻辑：

```python
import numpy as np
import pandas as pd

def time_series_cv_evaluation(y, model_func, horizon=3, initial_window=24):
    """
    时间序列交叉验证逻辑示例
    :param y: 时间序列数组/Series
    :param model_func: 接收训练数据并返回未来 horizon 期预测值的函数
    :param horizon: 预测步长（例如未来 3 个月）
    :param initial_window: 初始训练集大小
    """
    errors = []
    n = len(y)
    
    # 滚动原点从 initial_window 开始，到 n - horizon 结束
    for i in range(initial_window, n - horizon + 1):
        train = y[:i]
        test = y[i : i + horizon]
        
        # 模型预测
        preds = model_func(train, horizon)
        
        # 计算当前窗口的误差（例如 MAE）
        mae = np.mean(np.abs(test - preds))
        errors.append(mae)
        
    return np.mean(errors)
```

---

## 四、 总结：预测模型验收清单

当别人拿来一个预测模型宣称“准确率极高”时，你可以用这份清单进行验收：

1. **有没有基线对比？** 
   - 复杂模型必须与“季节朴素基线（Seasonal Naïve）”进行指标（如 MASE）PK，胜出才有意义。
2. **误差是在测试集还是训练集上算的？** 
   - 训练集误差低毫无价值，必须看测试集或时间序列交叉验证误差。
3. **验证过程是否严格遵守时间顺序？** 
   - 确认没有发生“偷看未来数据”的现象，采用滚动预测原点（Time Series CV）评估模型的鲁棒性。
