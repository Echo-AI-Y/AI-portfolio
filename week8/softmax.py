import numpy as np

def softmax(z):
    # 减去最大值：防 exp 溢出，结果不变
    z = z - z.max()          # 减最大值：防 exp 溢出，结果不变
    e = np.exp(z)
    return e / e.sum()

logits = np.array([2.0, 1.0, 0.1])
p = softmax(logits)
print("logits:", logits)
print("softmax 概率:", np.round(p, 4))
print("概率和:", round(p.sum(), 6))
