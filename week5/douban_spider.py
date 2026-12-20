"""简易豆瓣电影 Top250 爬虫：真实请求失败自动降级到内置模拟数据。"""
import re
import requests
import time
from bs4 import BeautifulSoup

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/158.0.0.0 Safari/537.36 Edg/158.0.0.0"
}
URL = "https://movie.douban.com/top250"

MOCK_HTML = """
<ol class="grid_view">
  <li><div class="info"><span class="title">肖申克的救赎</span><span class="rating_num">9.7</span><span class="year">(1994)</span></div></li>
  <li><div class="info"><span class="title">霸王别姬</span><span class="rating_num">9.6</span><span class="year">(1993)</span></div></li>
  <li><div class="info"><span class="title">阿甘正传</span><span class="rating_num">9.6</span><span class="year">(1994)</span></div></li>
</ol>
"""

def get_year(item):
    """年份兼容两种页面：模拟数据的 .year 标签，真实页面的 .bd 描述文本。"""
    y = item.select_one(".year")
    if y:
        return y.get_text(strip=True).strip("()")
    desc = item.select_one(".bd p")
    if desc:
        # \d{4}提取前四位数字
        m = re.search(r"\d{4}", desc.get_text())
        if m:
            # group()用来获取匹配的文本
            return m.group()
    return ""

class MovieSpider:
    # headers=None 先占位，后续可能需要传入headers参数
    def __init__(self, url, headers=None):
        self.url = url
        self.headers = headers or HEADERS

    def fetch(self):
        try:
            # headers=self.headers 把当前的headers属性传入requests.get
            r = requests.get(self.url, headers=self.headers, timeout=8)
            if r.status_code == 200:
                print("数据来源: 真实请求")
                return r.text
            print(f"数据来源: 模拟数据（状态码 {r.status_code}）")
        except requests.RequestException as e:
            print(f"数据来源: 模拟数据（{type(e).__name__}）")
        return MOCK_HTML

    def parse(self, html):
        soup = BeautifulSoup(html, "html.parser")
        movies = []
        for item in soup.select("ol.grid_view li"):
            title = item.select_one(".title")
            rating = item.select_one(".rating_num")
            # 检查标题和评分是否存在
            if not (title and rating):
                continue
            movies.append({
                "title": title.get_text(strip=True),
                "rating": rating.get_text(strip=True),
                "year": get_year(item),
            })
        return movies

    def run(self):
        html = self.fetch()
        time.sleep(0.5)
        movies = self.parse(html)
        if not movies:
            print("页面无有效条目 → 再用模拟数据解析")
            movies = self.parse(MOCK_HTML)
        return movies

if __name__ == "__main__":
    spider = MovieSpider(URL)
    movies = spider.run()
    print(f"共 {len(movies)} 部电影")
    for i, m in enumerate(movies[:10], 1):
        # {i:>2} 表示将i右对齐，占2个字符宽度
        print(f"{i:>2}. {m['title']} ({m['year']}) 评分 {m['rating']}")
