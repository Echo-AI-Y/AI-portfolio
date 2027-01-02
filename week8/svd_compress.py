import numpy as np

# 造一张 32×32 的"灰度图"：圆 + 渐变 + 噪点
n = 32
# 生成32x32的网格
yy, xx = np.mgrid[0:n, 0:n]
# 创建一个圆心在(16,16)、半径为10的圆，圆内的像素基础值200，再加上x轴方向的线性渐变
img = ((xx - 16)**2 + (yy - 16)**2 < 10**2).astype(float) * 200 + xx * 3.0
# 添加随机噪声
img += np.random.default_rng(0).normal(0, 5, img.shape)

U, S, Vt = np.linalg.svd(img)
print("奇异值前5个:", np.round(S[:5], 1))
for k in [1, 3, 6, 12]:
    # 取前k个分量拼回图片，k越大，图片越接近原图
    recon = U[:, :k] @ np.diag(S[:k]) @ Vt[:k, :]
    err = np.linalg.norm(img - recon) / np.linalg.norm(img)
    print(f"k={k:2d}  相对误差={err:.4f}  存储 {n*n} -> {n*k + k + k*n}")
