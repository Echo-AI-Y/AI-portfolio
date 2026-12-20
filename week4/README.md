# 第 4 周：面向对象 + 文件读写

从"函数"进到"类"：把数据和操作它的方法打包成对象；再学会让程序读写磁盘文件。本周六个文件，逐日递进，最后一个是把类、函数、文件读写、os 目录操作串成一个能用的文件整理工具。

## 运行

```powershell
py -3.12 week4\file_organizer.py
```

程序会先造一个 `test_desktop` 测试文件夹和 6 个测试文件，然后按扩展名把它们分到子文件夹，并打印整理前后的对比。

## 文件说明

| 文件 | 知识点 |
|---|---|
| `classes.py` | 类与对象：`class` 定义、`__init__` 构造、`self` 是对象自己、方法定义与调用 |
| `class_advance.py` | 类变量（所有对象共享）、`__str__` 控制打印显示、`_balance` 下划线约定私有 + 封装 |
| `inherit.py` | 继承（阶段 1 考点）：`class Dog(Animal)`、`super().__init__`、方法重写、`isinstance` |
| `file_io.py` | 文本读写：`with open` 自动关文件、`w` 覆盖 / `r` 只读 / `a` 追加、`encoding="utf-8"` 防乱码 |
| `json_csv.py` | 结构化数据与表格数据：`json.dump/load`（`ensure_ascii=False`）、`csv.writer/reader`（`utf-8-sig`） |
| `file_organizer.py` | 综合项目：按扩展名分类文件（函数 + 文件读写 + os 目录操作） |

## 分类规则

| 分类 | 扩展名 |
|---|---|
| 图片 | `.png` `.jpg` `.jpeg` `.gif` `.bmp` |
| 文档 | `.txt` `.md` `.docx` `.pdf` |
| 代码 | `.py` `.js` `.html` `.css` |
| 数据 | `.json` `.csv` `.xlsx` |
| 其他 | 以上都不匹配的扩展名 |

`os.path.splitext` 拆出扩展名并 `.lower()` 统一小写；`os.listdir` 列出内容、`os.path.isfile` 跳过子文件夹（避免重复整理）；`shutil.move` 移动文件，`os.makedirs(exist_ok=True)` 保证目标文件夹存在且重复运行不报错。

## 运行示例

```
整理前: ['data.csv', 'main.py', 'notes.md', 'photo.png', 'random.xyz', 'resume.docx']
  data.csv -> 数据/
  main.py -> 代码/
  notes.md -> 文档/
  photo.png -> 图片/
  random.xyz -> 其他/
  resume.docx -> 文档/
共整理 6 个文件
整理后: ['代码', '其他', '图片', '数据', '文档']
  图片/: ['photo.png']
  文档/: ['notes.md', 'resume.docx']
  代码/: ['main.py']
  数据/: ['data.csv']
  其他/: ['random.xyz']
```

## 运行截图
![运行截图](screenshots/file_organizer.png)