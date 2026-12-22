import numpy as np

u = np.array([1, 2, 3])
v = np.array([4, 5, 6])
# dot:点积 对应元素相乘再相加
print("点积 u·v =", np.dot(u, v))
# linalg.norm 向量长度:模长  round取四位小数
print("向量长度 |u| =", round(np.linalg.norm(u), 4))

A = np.array([[1, 2], [3, 4]])
B = np.array([[5, 6], [7, 8]])
# @:结果第i行第j列的元素是A的第i行与B的第j列对应元素乘积之和
print("矩阵乘 A@B:\n", A @ B)
# T:转置
print("A 转置:\n", A.T)
# linalg.det:行列式 ac-bd
print("A 的行列式:", round(np.linalg.det(A), 4))
