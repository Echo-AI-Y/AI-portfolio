import numpy as np

np.random.seed(7)
# 100条正态分布的身高数据，均值为170，标准差为6
height = np.random.normal(170, 6, 100)
# 体重数据，与身高强正相关，均值为0，标准差为3
weight = 0.7 * height + np.random.normal(0, 3, 100)   # 身高体重强正相关
# 成绩数据，与身高体重无关，均值为75，标准差为10
score  = np.random.normal(75, 10, 100)
# vstack()垂直堆叠，将三组数据堆叠成一个矩阵
data = np.vstack([height, weight, score])
# corrcoef()计算相关性矩阵
C = np.corrcoef(data)
print("相关性矩阵 (身高/体重/成绩):\n", np.round(C, 3))
print("身高-体重相关系数:", round(C[1,0], 4), "(强正相关)")
print("身高-成绩相关系数:", round(C[0,2], 4), "(接近0)")
