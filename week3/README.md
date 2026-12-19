# 第 3 周：函数 / 闭包 / 装饰器 / 递归

从"代码写在一坨"升级到"拆成一个个函数"。本周六个文件，逐日递进，最后一个是把第 2 周的成绩管理重构成函数版。

## 运行

```powershell
py -3.12 week3\scores_func.py
```

按菜单输入 `1` 查看 / `2` 添加 / `3` 排名 / `4` 查找 / `0` 退出。

## 文件说明

| 文件 | 知识点 |
|---|---|
| `functions.py` | 函数定义、调用、`return` 返回值 |
| `params.py` | 默认参数、多返回值、`*args`；浅拷贝共享嵌套 / 深拷贝完全复制 |
| `closure.py` | 作用域、闭包（函数记住外层变量）、`nonlocal` |
| `decorator.py` | `@timer` 计时装饰器、`*args/**kwargs` 万能参数、`@wraps` 保留函数名 |
| `recursion.py` | 递归两要素（终止条件 + 递推关系）；优缺点 |
| `scores_func.py` | 综合项目：函数版成绩管理（查看/添加/排名/查找） |

## 重构前后对比

第 2 周的 `scores.py` 把查看、添加、排名、查找的逻辑全堆在一个 `while True` 主循环里，改一处容易碰别处。本周的 `scores_func.py` 把每个功能拆成独立函数：`avg` / `show_all` / `add_student` / `ranking` / `find`，`main()` 里只剩 6 行分发——`choice == "1"` 就调 `show_all()`，不再塞几十行逻辑。功能完全一样，但每个功能各自独立，改一处不影响别处。

## 运行截图
![运行截图](screenshots/scores_func1.png)
![运行截图](screenshots/scores_func2.png)
