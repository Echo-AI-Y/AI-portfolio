def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)

print("5! =", factorial(5))

def fib(n):
    if n <= 1:
        return n
    return fib(n - 1) + fib(n - 2)

print("fib(10) =", fib(10))

def sum_list(nums):
    if not nums:
        return 0
    return nums[0] + sum_list(nums[1:])

print("sum =", sum_list([1, 2, 3, 4, 5]))

# 斐波那契数列
def fun(n):
    if n == 1:
        return 1
    if n == 2:
        return 1
    return fun(n - 1) + fun(n - 2)
print("fib(10) =", fun(10))
