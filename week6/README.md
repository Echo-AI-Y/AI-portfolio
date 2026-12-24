# 阶段 2 · 第 1 周：AI 数学基础（NumPy 手写拟合）

用 NumPy 从零验证导数、最小二乘与梯度下降，并在带噪声数据上用两种方法拟合直线。

## 运行
py -3.12 week6\fit_project.py
（依赖：numpy 2.3.4）

## 文件说明
- numpy_basics.py：数组、shape、linspace、逐元素运算
- vector_ops.py：点积、范数、矩阵乘 @、转置、行列式
- derivative.py：中心差分数值导数 + sin(x)/x 极限
- least_squares.py：手写闭式解 w = (XᵀX)⁻¹Xᵀy，对比内置 lstsq
- gradient_descent.py：x = x - lr·df(x) 求二次函数最小值
- fit_project.py：最小二乘 vs 梯度下降拟合带噪声直线

## 两个核心公式
- 最小二乘闭式解：w = (XᵀX)⁻¹ Xᵀy
- 梯度下降更新：参数 -= lr × 对参数的偏导

## 运行示例
真实参数 (截距, 斜率): [1.0, 2.5]
最小二乘 w: [1.3214 2.3981]
梯度下降 w: [1.3213 2.3981]
两者差距: [0. 0.]

![运行截图](screenshots/fit_project.png)
