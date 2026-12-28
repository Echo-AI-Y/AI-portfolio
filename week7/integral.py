import numpy as np

def f(x): return x ** 2
# 区间为 [0, 1] 分成 10000 份
a, b, N = 0.0, 1.0, 10000
# 每个小矩形的宽度
dx = (b - a) / N
xs = np.linspace(a, b, N + 1)
# 取每个小矩形的左端点的函数值作为高度
rect = (f(xs[:-1]) * dx).sum()
# 梯形法 取每个小矩形的左端点和右端点的函数值的平均值作为高度
trap = ((f(xs[:-1]) + f(xs[1:])) / 2 * dx).sum()
print("矩形法 ∫0~1 x² dx =", round(rect, 10))
print("梯形法 ∫0~1 x² dx =", round(trap, 10))
print("理论值 1/3 =", round(1/3, 10))
