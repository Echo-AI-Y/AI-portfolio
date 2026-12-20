class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return f"{self.name} 发出声音"

class Dog(Animal):
    def __init__(self, name, breed):
        super().__init__(name)
        self.breed = breed

    def speak(self):
        return f"{self.name}（{self.breed}）汪汪"

class Cat(Animal):
    def speak(self):
        return f"{self.name} 喵喵"

d = Dog("小黑", "中华田园犬")
c = Cat("小花")
print(d.speak())
print(c.speak())
print(d.name, d.breed)
# isinstance() 函数用于判断对象是否属于某个类，返回布尔值
print(isinstance(d, Animal))
