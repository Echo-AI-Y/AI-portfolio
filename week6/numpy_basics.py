import numpy as np

a = np.array([1, 2, 3, 4])
print("一维数组:", a)
# shape 表示每个元素的个数，dtype 表示数据类型
print("形状:", a.shape, "类型:", a.dtype)

A = np.array([[1, 2], [3, 4]])
print("二维数组:\n", A)
print("形状:", A.shape, "类型:", A.dtype)
print("逐元素乘2:\n", A * 2)

# linspace 创建等差数列
x = np.linspace(0, 1, 5)
y = 2 * x + 1
print("x:", x)
print("y = 2x + 1:", y)
