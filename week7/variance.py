import numpy as np

d = np.array([2., 4., 4., 4., 5., 5., 7., 9.])
# .mean() 全部元素的平均值
print("均值:", d.mean())
print("总体方差(/n):", round(((d - d.mean())**2).mean(), 4), "np.var:", round(np.var(d), 4))
print("样本方差(/(n-1)):", round(((d - d.mean())**2).sum()/(len(d)-1), 4), "np.var(ddof=1):", round(np.var(d, ddof=1), 4))
# 标准差为方差的平方根,如果ddof=1,则为样本标准差,若为ddof=0,则为总体标准差
print("样本标准差:", round(np.std(d, ddof=1), 4))
