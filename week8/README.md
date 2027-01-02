# 阶段 2 · 第 3 周：交叉熵与奇异值（SVD 压缩）

手写 softmax、交叉熵与梯度检验，并用 SVD 低秩近似压缩一张 32×32 灰度图。

## 运行
py -3.12 week8\svd_compress.py
（依赖：numpy 2.3.4）

## 文件说明
- softmax.py：打分变概率，减 max 防 exp 溢出
- cross_entropy.py：−Σ y·log(p)，one-hot 下只剩 −log(p_正确)
- ce_gradient.py：数值梯度验证 softmax+交叉熵的梯度 = p − y
- svd_basics.py：A = U·diag(S)·Vt，S² = AᵀA 特征值
- svd_lowrank.py：只留前 k 个奇异值重建矩阵，看误差下降
- svd_compress.py：SVD 低秩压缩 32×32 灰度图

## 两个核心公式
- softmax + 交叉熵梯度：∂L/∂z = p − y
- SVD 低秩近似：A_k = U[:, :k] @ diag(S[:k]) @ Vt[:k, :]
  存储 n·k + k + k·n（原图 n²）

## 运行示例
奇异值前5个: [4427.7  816.8  616.9  488.2  267.8]
k= 1  相对误差=0.2611  存储 1024 -> 65
k= 3  相对误差=0.1355  存储 1024 -> 195
k= 6  相对误差=0.0272  存储 1024 -> 390
k=12  相对误差=0.0175  存储 1024 -> 780

![运行截图](screenshots/svd_compress.png)
