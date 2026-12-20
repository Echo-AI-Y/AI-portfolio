import json
import csv

students = [
    {"name": "宇宸", "score": 85.3},
    {"name": "小明", "score": 64.3},
]

with open("students.json", "w", encoding="utf-8") as f:
    # json.dump() 将 Python 对象写入 JSON 文件
    # ensure_ascii=False 避免 ASCII 码字符被转义
    # indent=2 缩进2个字符，使 JSON 文件更易读
    json.dump(students, f, ensure_ascii=False, indent=2)

with open("students.json", "r", encoding="utf-8") as f:
    # json.load() 从 JSON 文件读取数据并转换为 Python 对象
    loaded = json.load(f)
print("json 读回:", loaded)
print("第一个人:", loaded[0]["name"])

# newline="" 避免出现多余空行
with open("students.csv", "w", encoding="utf-8-sig", newline="") as f:
    # 创建一个 CSV 写入器
    writer = csv.writer(f)
    # 写入表头
    writer.writerow(["姓名", "分数"])
    for s in students:
        # 写入数据行
        writer.writerow([s["name"], s["score"]])

with open("students.csv", "r", encoding="utf-8-sig", newline="") as f:
    for row in csv.reader(f):
        print(row)
