import time
from functools import wraps

def timer(func):
    @wraps(func)
    # *args 打包成元组, **kwargs 打包成字典，方便接收不定数量的参数
    def wrapper(*args, **kwargs):
        # 记录开始时间
        start = time.perf_counter()
        # 调用被装饰的函数
        result = func(*args, **kwargs)
        # 记录结束时间
        # func.__name__ 获取原函数名
        end = time.perf_counter()
        print(f"[{func.__name__}] 耗时 {end - start:.6f} 秒")
        return result
    return wrapper

# 把函数装饰起来，增加计时功能，而且只装饰贴近的函数
# 等价于 add = timer(add)
@timer
def add(a, b):
    time.sleep(0.01)
    return a + b

print(add(3, 5))
print(add.__name__)
