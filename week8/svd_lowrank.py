import numpy as np

np.random.seed(0)
a = np.array([1., 2., 3., 4., 5., 6.])
b = np.array([2., 1., 0., -1., -2., -3.])
c = np.array([1., 0., 1., 0., 1., 0.])

# outer(a, b) = a列 * b行
M = np.outer(a, b) + 0.8 * np.outer(c, c) + 0.05 * np.random.randn(6, 6)
U, S, Vt = np.linalg.svd(M)
print("奇异值:", [round(float(s), 2) for s in S])
for k in [1, 2, 3, 6]:
    # 只拿前k个奇异值，U的前k列和Vt的前k行
    # k越小，重建误差越大
    Mk = U[:, :k] @ np.diag(S[:k]) @ Vt[:k, :]
    err = np.linalg.norm(M - Mk)
    print(f"k={k}  重建误差={err:.4f}")
