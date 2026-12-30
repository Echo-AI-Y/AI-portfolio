import numpy as np

def cross_entropy(p, y):
    return -(y * np.log(p)).sum()

y = np.array([1., 0., 0.])                    # 真实类别是 0（one-hot）
# 预测值越低，交叉熵越高
print("预测对(0.7):", round(cross_entropy(np.array([0.7, 0.2, 0.1]), y), 4))
print("更确定(0.95):", round(cross_entropy(np.array([0.95, 0.03, 0.02]), y), 4))
print("预测错(0.1):", round(cross_entropy(np.array([0.1, 0.8, 0.1]), y), 4))
