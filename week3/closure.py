def make_counter():
    count = 0
    def counter():
        # nonlocal作用用来声明count是外层函数的局部变量，允许内部函数修改它
        nonlocal count
        count += 1
        return count
    return counter

c1 = make_counter()
print(c1(), c1(), c1())
c2 = make_counter()
print("c2:", c2())

def make_power(n):
    def power(x):
        return x ** n
    return power

square = make_power(2)
cube = make_power(3)
print(square(5), cube(5))
