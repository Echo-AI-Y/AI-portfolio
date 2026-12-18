def greet(name, greeting="你好"):
    return f"{greeting}，{name}！"

print(greet("宇宸"))
print(greet("小明", "早上好"))
print(greet("小红", greeting="欢迎"))

def min_max(nums):
    return min(nums), max(nums)

low, high = min_max([3, 1, 9, 5])
print(f"最小 {low}，最大 {high}")

def total(*nums):
    return sum(nums)

print(total(1, 2, 3))
print(total(10, 20))

import copy
original = [1, [2, 3]]
shallow = original.copy()
deep = copy.deepcopy(original)
shallow[1][0] = 99
print("原:", original)
print("浅:", shallow)
print("深:", deep)
