import numpy as np

# 真实关系 y = 2x + 1，造 5 个样本
x = np.array([0., 1., 2., 3., 4.])
y = 2 * x + 1
print("样本点 (x, y):", x, y)
# 设计矩阵 X：第一列全 1（截距项），第二列是 x
# column_stack() 用于将数组按列堆叠，np.ones_like() 创建一个全 1 的数组
X = np.column_stack([np.ones_like(x), x])
print("设计矩阵 X:\n", X)

# 最小二乘闭式解：w = (X^T X)^(-1) X^T y
# 先进行矩阵转置(X.T) 再用 @ 运算符进行矩阵乘法
# 最后用 np.linalg.inv() 计算逆矩阵 {原矩阵乘逆矩阵等于单位矩阵}
w = np.linalg.inv(X.T @ X) @ X.T @ y
# X
# ↓ 转置
# X.T
# ↓ X.T @ X
# [[5, 10],
#  [10, 30]]
# ↓ np.linalg.inv() 求逆
# [[0.6, -0.2],
#  [-0.2, 0.1]]
print("手写闭式解 w (截距, 斜率):", w)

# 对比 numpy 内置
# np.linalg.lstsq() 计算最小二乘解
w_builtin = np.linalg.lstsq(X, y, rcond=None)[0]
print("内置 lstsq  w:", w_builtin)
