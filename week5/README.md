# 第 5 周：简易豆瓣电影 Top250 爬虫

补齐阶段 1 的第二个验收项目——用 `requests` 发请求、`BeautifulSoup` 解析 HTML、把结果存成 json/csv。全周做成**双模式**：真实请求失败自动降级到内置模拟数据，断网也能跑、能交付。做完这周，阶段 1 的两个项目（文件整理工具 + 豆瓣爬虫）就都齐了。

## 运行

```powershell
cd week5
py -3.12 douban_spider.py       # 爬 Top250 并打印 Top10
py -3.12 save_results.py        # 把结果存成 movies.json / movies.csv
```

> 两个文件要**在 week5 目录下运行**：`save_results.py` 里 `from douban_spider import ...` 导入同目录的模块，换目录会找不到。

## 文件说明

| 文件 | 知识点 |
|---|---|
| `http_basic.py` | HTTP 请求：`requests.get`、`status_code`（200/403/404/500）、`timeout` 防卡死、`try/except` 兜底 |
| `html_parse.py` | HTML 解析：`BeautifulSoup(html, "html.parser")` 解析成树、`select_one` 一个 vs `select` 全部、`get_text(strip=True)` |
| `extract_list.py` | 批量提取：层级选择器 `ol.grid_view li`、列表套字典（`movies.append({...})`，week2 老朋友）、`strip("()")` |
| `robust_fetch.py` | 稳健性：`headers` + User-Agent 过简单反爬、双模式降级、`time.sleep(0.5)` 礼貌爬虫 |
| `douban_spider.py` | 综合项目：`MovieSpider` 类封装（属性 url/headers，方法 fetch/parse/run）、`get_year` 正则兼容两种页面、`run` 二次兜底 |
| `save_results.py` | 结果存盘：`json.dump/load`（复用 week4）、`csv.writer`（复用 week4）、读回验证 |

## 双模式设计

```
fetch(url) ── 成功(200) ──→ 真实页面 HTML ─┐
          └─ 失败(异常/非200) → MOCK_HTML 模拟页 ─┴─→ parse(html) ─→ 电影列表
```

`fetch` 用 `try/except` 接网络异常、用 `if status_code == 200` 判断坏状态（**404/403 不抛异常，必须显式判断**）。两条路都返回 HTML，汇合到同一段 `parse` 解析。`run` 里还有二次兜底：真实页解析出 0 条（如被反爬返回验证页）再用模拟数据解析一次，保证有输出。

## 存盘说明

- `movies.json`：`json.dump(movies, f, ensure_ascii=False, indent=2)` —— `ensure_ascii=False` 让中文按原样写入（否则变成 `\u5b87\u5b99`），`indent=2` 让文件带缩进好看。
- `movies.csv`：`open(..., encoding="utf-8-sig", newline="")` —— `utf-8-sig` 多一个 BOM 头，让 Excel 双击打开不乱码；每行一个列表，`writer.writerow([排名, 电影, 年份, 评分])`。

`save_results.py` 用 `spider.run()` 存**真实数据**（联网时 25 部）。如果网络不稳、想要稳定输出，把 `movies = spider.run()` 改成 `movies = spider.parse(MOCK_HTML)` 即可降级存成 3 条样例——`run()` 内部本身也有双模式兜底，断网不会崩。

## 运行示例

```
数据来源: 真实请求
共 25 部电影
 1. 肖申克的救赎 (1994) 评分 9.7
 2. 霸王别姬 (1993) 评分 9.6
 3. 泰坦尼克号 (1997) 评分 9.5
 ...
10. 楚门的世界 (1998) 评分 9.4
```

存盘运行（真实数据版）：

```
数据来源: 真实请求
已保存 movies.json 和 movies.csv
json 读回条数: 25
第一条: {'title': '肖申克的救赎', 'rating': '9.7', 'year': '1994'}
```

## 运行截图
![运行截图](screenshots/save_results.png)
