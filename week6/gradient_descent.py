# 用梯度下降求 f(x) = (x - 3)^2 的最小值，理论最小点 x = 3
def f(x):
    return (x - 3) ** 2

def df(x):
    return 2 * (x - 3)   # 解析导数

x = 0.0
lr = 0.1
for step in range(30):
    # 向反方向移动
    x = x - lr * df(x)
    if step < 5 or step == 29:
        print(f"第{step+1:2d}步  x={x:.5f}  f(x)={f(x):.6f}")
print("收敛到 x =", round(x, 5), "（理论 3.0）")
