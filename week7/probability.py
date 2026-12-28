import numpy as np

np.random.seed(0)   # 固定随机种子，结果可复现
coin = np.random.randint(0, 2, size=10000)
print("伯努利(硬币)正面比例:", round(coin.mean(), 4), "(理论 0.5)")

norm = np.random.normal(0, 1, size=10000)
print("正态均值:", round(norm.mean(), 4), "标准差:", round(norm.std(), 4), "(理论 0 和 1)")

# (norm > -1) & (norm < 1) 生成一个布尔数组，表示norm中的元素是否落在[-1,1]之间
print("落在[-1,1]比例:", round(((norm > -1) & (norm < 1)).mean(), 4), "(理论约 0.6827)")
