students = {
    "宇宸": [88, 92, 76],
    "小明": [65, 70, 58],
    "小红": [95, 98, 92],
}

def avg(scores):
    return sum(scores) / len(scores)

def show_all():
    for name, scores in students.items():
        print(f"{name}: {scores}  平均 {avg(scores):.1f}")

def add_student():
    name = input("姓名: ").strip()
    if not name:
        print("姓名不能为空")
        return
    if name in students:
        print("该学生已存在")
        return
    raw = input("成绩（空格分隔）: ")
    scores = []
    for x in raw.split():
        try:
            scores.append(float(x))
        except ValueError:
            print("成绩必须是数字")
            return
    if not scores:
        print("成绩不能为空")
        return
    students[name] = scores
    print(f"已添加 {name}")

def ranking():
    pairs = []
    for name, scores in students.items():
        pairs.append((avg(scores), name))
    pairs.sort(reverse=True)
    for i, (a, n) in enumerate(pairs, 1):
        print(f"第{i}名 {n}  平均 {a:.1f}")

def find():
    name = input("要查找的姓名: ").strip()
    if name in students:
        print(f"{name}: {students[name]}  平均 {avg(students[name]):.1f}")
    else:
        print("查无此人")

def main():
    while True:
        print("\n1 查看  2   添加  3 排名  4 查找  0 退出")
        choice = input("选择: ")
        try:
            if choice == "1":
                show_all()
            elif choice == "2":
                add_student()
            elif choice == "3":
                ranking()
            elif choice == "4":
                find()
            elif choice == "0":
                print("再见")
                break
            else:
                print("无效的选择")
        except ValueError:
            print("请输入0~4")

if __name__ == "__main__":
    main()
