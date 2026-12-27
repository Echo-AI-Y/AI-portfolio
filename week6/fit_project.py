import numpy as np

# 生成一个随机种子，确保结果可重复
np.random.seed(42)
# 用linspace生成30个等间距的数，从0到10
x = np.linspace(0, 10, 30)
# 生成y值，真实斜率2.5，截距1.0，噪声服从均值为0，标准差为1的正态分布
y = 2.5 * x + 1.0 + np.random.normal(0, 1.0, size=len(x))   # 真实斜率2.5 截距1.0 + 噪声

# 方法一：最小二乘闭式解
# 构造设计矩阵X
X = np.column_stack([np.ones_like(x), x])
# 计算最小二乘解
w_ls = np.linalg.inv(X.T @ X) @ X.T @ y

# 方法二：梯度下降求同一条直线
b, k = 0.0, 0.0
lr = 0.01
# 样本数量
n = len(x)
for _ in range(2000):
    # 预测值
    pred = b + k * x
    # 误差
    err = pred - y
    # 更新截距和斜率
    # 对b求偏导
    b -= lr * (2 / n) * err.sum()  # 梯度下降更新截距
    # 对k求偏导
    k -= lr * (2 / n) * (err * x).sum()  # 梯度下降更新斜率
w_gd = np.array([b, k])

print("真实参数 (截距, 斜率): [1.0, 2.5]")
print("最小二乘 w:", np.round(w_ls, 4))
print("梯度下降 w:", np.round(w_gd, 4))
print("两者差距:", np.round(np.abs(w_ls - w_gd), 4))
