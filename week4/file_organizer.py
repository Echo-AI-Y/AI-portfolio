import os
# shutil用于文件夹的复制和移动
import shutil

CATEGORY = {
    "图片": {".png", ".jpg", ".jpeg", ".gif", ".bmp"},
    "文档": {".txt", ".md", ".docx", ".pdf"},
    "代码": {".py", ".js", ".html", ".css"},
    "数据": {".json", ".csv", ".xlsx"},
}

def classify(filename):
    # os.path.splitext() 分离文件名和扩展名
    ext = os.path.splitext(filename)[1].lower()
    for name, exts in CATEGORY.items():
        if ext in exts:
            return name
    return "其他"

def organize(folder):
    moved = 0
    # os.listdir(folder) 列出文件夹中的所有文件和子文件夹
    for name in os.listdir(folder):
        # src = 源文件路径
        src = os.path.join(folder, name)
        # 如果不是文件，则跳过
        if not os.path.isfile(src):
            continue
        # 调用classify函数，根据文件名分类
        cat = classify(name)
        # 创建目标文件夹（如果不存在）
        dst_dir = os.path.join(folder, cat)
        os.makedirs(dst_dir, exist_ok=True)
        # 移动文件
        shutil.move(src, os.path.join(dst_dir, name))
        print(f"  {name} -> {cat}/")
        moved += 1
    return moved

if __name__ == "__main__":
    test = "test_desktop"
    # os.makedirs 创建文件夹判断文件夹是否存在
    os.makedirs(test, exist_ok=True)
    for n in ["photo.png", "resume.docx", "main.py", "data.csv", "notes.md", "random.xyz"]:
        with open(os.path.join(test, n), "w", encoding="utf-8") as f:
            f.write("test")

    # sorted() 按照字母顺序排序
    print("整理前:", sorted(os.listdir(test)))
    n = organize(test)
    print(f"共整理 {n} 个文件")
    print("整理后:", sorted(os.listdir(test)))
    for cat in ["图片", "文档", "代码", "数据", "其他"]:
        p = os.path.join(test, cat)
        # 如果是文件夹则打印里面的内容
        if os.path.isdir(p):
            print(f"  {cat}/: {sorted(os.listdir(p))}")
