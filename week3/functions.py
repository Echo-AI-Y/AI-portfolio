def greet(name):
    return f"你好，{name}！"

print(greet("宇宸"))
print(greet("小明"))

def add(a, b):
    return a + b

result = add(3, 5)
print(f"3 + 5 = {result}")

def bmi(height, weight):
    return weight / (height ** 2)

print(f"BMI: {bmi(1.80, 65):.2f}")
