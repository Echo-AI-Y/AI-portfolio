import numpy as np

def softmax(z):
    z = z - z.max()
    e = np.exp(z)
    return e / e.sum()

def loss(z, y):
    return -(y * np.log(softmax(z))).sum()

z = np.array([2.0, 1.0, 0.1])
y = np.array([1.0, 0.0, 0.0])

# 计算损失函数关于z的导数
grad_analytic = softmax(z) - y        # 解析梯度：p - y


# 不依靠解析梯度，通过数值方法计算梯度
h = 1e-5
grad_num = np.zeros_like(z)
for i in range(len(z)):
    zp, zm = z.copy(), z.copy()
    zp[i] += h
    zm[i] -= h
    grad_num[i] = (loss(zp, y) - loss(zm, y)) / (2 * h)

print("解析梯度 p-y:", np.round(grad_analytic, 4))
print("数值梯度    :", np.round(grad_num, 4))
print("最大误差:", np.max(np.abs(grad_analytic - grad_num)))
