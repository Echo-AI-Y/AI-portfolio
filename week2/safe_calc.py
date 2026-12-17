while True:
    expr = input("输入算式，如 12 / 4（输入 q 退出）: ")
    if expr == "q":
        break
    parts = expr.split()
    if len(parts) != 3:
        print("格式：数字 运算符 数字")
        continue
    a, op, b = parts
    try:
        a = float(a)
        b = float(b)
        if b == 0:
            raise Exception("除数不能为 0")
        if op == "+":
            print(a + b)
        elif op == "-":
            print(a - b)
        elif op == "*":
            print(a * b)
        elif op == "/":
            print(a / b)
        else:
            print("不支持的运算符")
    except ValueError:
        print("请输入数字")
    except Exception as e:
        print("发生错误", e)
