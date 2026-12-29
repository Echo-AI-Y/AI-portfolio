h = 1e-5
def F(x): return x ** 3 / 3      # x² 的原函数
def dF_num(x): return (F(x + h) - F(x - h)) / (2 * h)

# 第一层：对原函数求导，得到被积函数
print("F'(2) 数值:", round(dF_num(2.0), 4), " 理论 f(2)=x²=4")

# 第二层：用原函数算定积分（牛顿-莱布尼茨公式）
print("∫0~2 x² dx = F(2)-F(0) =", round(F(2) - F(0), 4), "理论 8/3 =", round(8/3, 4))
