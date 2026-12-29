# 阶段 2 · 第 2 周：统计直觉与数值积分

用 NumPy 手写协方差、方差、概率采样与数值积分，并用相关性矩阵分析变量关系。

## 运行
py -3.12 week7\correlation_project.py
（依赖：numpy 2.3.4）

## 文件说明
- covariance.py：手写协方差与相关系数，对比 np.cov / np.corrcoef
- variance.py：总体方差 / 样本方差(ddof=1) / 标准差
- probability.py：伯努利与正态采样、seed 可复现、大数定律
- integral.py：矩形法 / 梯形法数值积分 ∫₀¹x²dx
- fundamental_theorem.py：验证 F'(x)=f(x) 与 ∫ₐᵇf=F(b)−F(a)
- correlation_project.py：相关性矩阵分析身高/体重/成绩

## 核心公式
- 协方差：Σ(x−x̄)(y−ȳ) / (n−1)；相关系数 = 协方差 ÷ (两标准差之积)
- 微积分基本定理：∫ₐᵇ f(x)dx = F(b) − F(a)（F' = f）

## 运行示例
相关性矩阵 (身高/体重/成绩):
 [[ 1.     0.815 -0.157]
 [ 0.815  1.    -0.102]
 [-0.157 -0.102  1.   ]]
身高-体重相关系数: 0.8153 (强正相关)
身高-成绩相关系数: -0.1572 (接近0)

![运行截图](screenshots/correlation_project.png)
