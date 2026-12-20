path = "note.txt"

with open(path, "w", encoding="utf-8") as f:
    f.write("第一行\n")
    f.write("第二行\n")
    f.write("第三行\n")

with open(path, "r", encoding="utf-8") as f:
    content = f.read()
print("全文：")
print(content)

with open(path, "r", encoding="utf-8") as f:
    lines = f.readlines()
print("行数:", len(lines))
print("第一行:", lines[0].strip())

with open(path, "a", encoding="utf-8") as f:
    f.write("第四行\n")

with open(path, "r", encoding="utf-8") as f:
    print("追加后行数:", len(f.readlines()))
