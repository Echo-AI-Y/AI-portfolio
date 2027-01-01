import numpy as np

A = np.array([[3., 1.], [2., 4.]])
U, S, Vt = np.linalg.svd(A)
# 特征值 * 特征向量 = 0
# 奇异值 = 特征值开根号
print("奇异值 S:", np.round(S, 4))
print("U:\n", np.round(U, 4))
print("Vt:\n", np.round(Vt, 4))
print("U @ diag(S) @ Vt 还原:\n", np.round(U @ np.diag(S) @ Vt, 4))
print("S² :", np.round(S**2, 4))
print("eigvalsh(AᵀA):", np.round(np.linalg.eigvalsh(A.T @ A), 4))
