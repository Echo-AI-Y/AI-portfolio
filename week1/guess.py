import random

result = random.randint(1, 100)

for i in range(1,8):
    num = input(f"{i}次,请输入1-100的数字:")
    if not num.isdigit():
        print("请输入数字")
        continue
    guess = int(num)
    if guess > result:
        print("大了")
    elif guess < result:
        print("小了")
    elif guess == result:
        print(f"恭喜，第{i}次猜对了!")
        break
else:
    print(f"很遗憾，你没有猜对，正确答案是{result}")
