todos = []

while True:
    print("\n1 添加  2 查看  3 删除  0 退出")
    try:
        choice = input("选择: ")
        if choice not in ("1", "2", "3", "0"):
            raise Exception("输入必须是 0-3")
        if choice == "1":
            item = input("要做的事: ")
            if not item.isalpha():
                raise Exception("输入必须是文字")
            todos.append(item)
            print("已添加")
        elif choice == "2":
            if not todos:
                print("还没有待办")
            else:
                for i, item in enumerate(todos, 1):
                    print(f"{i}. {item}")
        elif choice == "3":
            idx = input("删除第几项: ")
            if not idx.isdigit():
                raise Exception("序号必须是数字")
            if not 1 <= int(idx) <= len(todos):
                raise Exception("序号不存在")
            removed = todos.pop(int(idx) - 1)
            print(f"已删除: {removed}")
        elif choice == "0":
            print("再见")
            break
    except Exception as e:
        print("异常处理",e)
