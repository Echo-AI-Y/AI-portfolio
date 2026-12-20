class Student:
    def __init__(self, name, scores):
        self.name = name
        self.scores = scores

    def avg(self):
        return sum(self.scores) / len(self.scores)

    def intro(self):
        return f"我是{self.name}，平均分{self.avg():.1f}"

s1 = Student("宇宸", [88, 92, 76])
s2 = Student("小明", [65, 70, 58])
print(s1.intro())
print(s2.intro())
print(f"{s1.name} 的平均分 {s1.avg():.1f}")
