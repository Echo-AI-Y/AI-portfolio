class Counter:
    count = 0

    def __init__(self, name):
        self.name = name
        Counter.count += 1

    # __str__ 方法用于 防止出现地址 返回对象的字符串表示
    def __str__(self):
        return f"Counter({self.name})"

c1 = Counter("A")
c2 = Counter("B")
print(c1, c2)
print("类变量 count =", Counter.count)
print(c1.count, c2.count)

class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self._balance = balance

    def deposit(self, amount):
        if amount <= 0:
            print("存款金额必须为正")
            return
        self._balance += amount

    def withdraw(self, amount):
        if amount > self._balance:
            print("余额不足")
            return
        self._balance -= amount

    def get_balance(self):
        return self._balance

acc = BankAccount("宇宸", 100)
acc.deposit(50)
acc.withdraw(30)
print(acc.owner, acc.get_balance())
acc.withdraw(1000)
print("最终余额", acc.get_balance())
