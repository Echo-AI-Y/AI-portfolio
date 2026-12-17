students = {
    "宇宸": [88, 92, 76],
    "小明": [65, 70, 58],
    "小红": [95, 98, 92],
}

while True:
    print("\n======== 成绩管理 ========")
    print("1 查看成绩  2 添加学生  3 平均分排名  4 查找学生  0 退出")
    choice = input("请输入你的选择: ")

    try:
        if choice == "1":
            for name, scores in students.items():
                average_score = sum(scores) / len(scores)
                print(f"{name}: {scores} 平均分: {average_score:.2f}")

        elif choice == "2":
            name = input("姓名: ").strip()
            if not name:
                print("姓名不能为空")
                continue
            if name in students:
                print("该学生已存在")
                continue
            raw = input("成绩（空格分隔，如 88 92 76）: ")
            scores = []
            # 设置一个开关，用于判断输入是否合法
            ok = True
            for x in raw.split():
                try:
                    scores.append(float(x))
                except ValueError:
                    ok = False
                    break
            # not ok 表示输入不合法
            if not ok or not scores:
                print("成绩必须是用空格分开的数字")
                continue
            # 例如:students[小强] = [66,88,99]
            students[name] = scores
            print(f"已添加 {name}")

        elif choice == "3":
            pairs = []
            for name, scores in students.items():
                pairs.append((sum(scores) / len(scores), name))
            # 排序从高到低
            pairs.sort(reverse=True)
            # 为每个元素编号，(avg, name)拆开分别取平均分和姓名
            for i, (avg, name) in enumerate(pairs, 1):
                print(f"第{i}名 {name}  平均 {avg:.1f}")

        elif choice == "4":
            name = input("要查找的姓名: ").strip()
            if name in students:
                scores = students[name]
                avg = sum(scores) / len(scores)
                print(f"{name}: {scores}  平均 {avg:.1f}")
            else:
                print("查无此人")

        elif choice == "0":
            print("再见")
            break

        else:
            print("菜单选项有误")
    except ValueError:
        print("请输入 0-4")