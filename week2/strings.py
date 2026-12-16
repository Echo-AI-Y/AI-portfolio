text = "  Hello PYTHON World  "

# 去除空行
clean = text.strip()
print(clean)
# 全部小写
print(clean.lower())
# 全部大写
print(clean.upper())
# 替换
print(clean.replace("World", "宇宸"))
# 分割
print(clean.split())
# 连接
print("-".join(["a", "b", "c"]))
# 是否包含
print("PYTHON" in clean)
# 第一个和最后一个字符
print(clean[0], clean[-1])
# 前五个字符
print(clean[:5])
# 反转
print(clean[::-1])
# 长度
print(len(clean))
