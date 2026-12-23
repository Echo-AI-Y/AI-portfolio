import numpy as np

def f(x):
    return x ** 2

# h=1e-5 一个很小的步长
def numerical_derivative(fn, x, h=1e-5):
    return (fn(x + h) - fn(x - h)) / (2 * h)

for x in [1.0, 2.0, 3.0]:
    d = numerical_derivative(f, x)
    print(f"x={x:.1f}  数值导数={d:.5f}  理论 2x={2*x:.5f}")

# 极限：x 趋近 0 时 sin(x)/x -> 1
for x in [0.1, 0.01, 0.001]:
    print(f"x={x:<6} sin(x)/x = {np.sin(x)/x:.6f}")

# sin(x)/x 的导数
def func(x):
    return np.sin(x)/x
for x in [0.1, 0.5, 1]:
    d_num = numerical_derivative(func, x)
    # 理论值
    d_theory = (x * np.cos(x) - np.sin(x)) / x ** 2
    print(f"x={x:<6} 数值导数={d_num:.6f} 理论导数={d_theory:.6f}")
