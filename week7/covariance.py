import numpy as np

x = np.array([1., 2., 3., 4., 5.])
y = np.array([2., 4., 5., 8., 10.])
n = len(x)
xm, ym = x.mean(), y.mean()
print(xm, ym)
# 手写协方差：各点偏离均值的乘积求平均
# np.cov分母为 n-1，为了保持一致这里也要除以 n-1
cov_manual = ((x - xm) * (y - ym)).sum() / (n - 1)
print("手写协方差:", round(cov_manual, 4))
# np.cov(x, y)[0, 1] 取出第 0 行第 1 列的值
print("np.cov     :", round(np.cov(x, y)[0, 1], 4))

# 相关系数 = 协方差 ÷ (两标准差之积)，归一化到 [-1, 1]
# ddof=1 表示分母为 n-1
r = cov_manual / (x.std(ddof=1) * y.std(ddof=1))
print("手写相关系数:", round(r, 4))
print("np.corrcoef :", round(np.corrcoef(x, y)[0, 1], 4))

neg_y = np.array([10., 8., 5., 4., 2.])
print("负相关协方差:", round(np.cov(x, neg_y)[0, 1], 4))
