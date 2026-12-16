text = input("输入一句话: ")
words = text.lower().split()
count = {}
for w in words:
    # 查找单词次数，如果不存在则返回0，否则返回当前值
    # count[w] 给字典添加或修改键值对
    # .get() 是字典的安全取值法
    count[w] = count.get(w, 0) + 1
# items()同时获取键和值,用word,n接受键和值，方便打印
for word, n in count.items():
    print(f"{word}: {n}")
