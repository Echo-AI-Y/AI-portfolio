python = {"宇宸", "小明", "小红", "小刚"}
ai = {"小明", "小红", "小李"}

# & 求交集
print("都参加:", python & ai)
# - 求差集
print("只参加python:", python - ai)
# | 求并集
print("全部:", python | ai)
# in 判断元素是否在集合中
print("小李在python吗:", "小李" in python)

# set()先将列表转换为集合,list()再将集合转换为列表
nums = [3, 1, 2, 3, 2, 1, 5]
print("去重:", list(set(nums)))

point = (3, 4)
x, y = point
print(f"x={x}, y={y}")
