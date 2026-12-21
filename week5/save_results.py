import json
import csv
from douban_spider import URL, MovieSpider

spider = MovieSpider(URL)
movies = spider.run()

with open("movies.json", "w", encoding="utf-8") as f:
    # ensure_ascii=False 保证中文不被转义 indent=2 使用两个空格
    json.dump(movies, f, ensure_ascii=False, indent=2)

# encoding="utf-8-sig" 保证中文不被转义
with open("movies.csv", "w", encoding="utf-8-sig", newline="") as f:
    # 创建一个 CSV 写入器
    writer = csv.writer(f)
    writer.writerow(["排名", "电影", "年份", "评分"])
    for i, m in enumerate(movies, 1):
        writer.writerow([i, m["title"], m["year"], m["rating"]])

print("已保存 movies.json 和 movies.csv")
with open("movies.json", "r", encoding="utf-8") as f:
    loaded = json.load(f)
print("json 读回条数:", len(loaded))
print("第一条:", loaded[0])
