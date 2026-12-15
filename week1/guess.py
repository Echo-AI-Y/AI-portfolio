import random

result = random.randint(1, 100)

while True:
    guess = int(input("猜一个1-100的数: "))
    if guess > result:
        print("大了")
    elif guess < result:
        print("小了")
    else:
        print("恭喜，猜对了!")
        break
