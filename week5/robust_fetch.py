import requests
import time
from bs4 import BeautifulSoup

HEADERS = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"}
MOCK_HTML = """
<ol class="grid_view">
  <li><div class="info">
    <span class="title">肖申克的救赎</span>
    <span class="rating_num">9.7</span>
    <span class="year">(1994)</span>
  </div></li>
</ol>
"""

def fetch(url):
    try:
        r = requests.get(url, headers=HEADERS, timeout=6)
        if r.status_code == 200:
            print("真实请求成功")
            return r.text
        print("状态码", r.status_code, "→ 降级")
    # requests.RequestException只包含请求异常，不包含状态码异常
    except requests.RequestException as e:
        print("请求异常", type(e).__name__, "→ 降级")
    return MOCK_HTML

html = fetch("https://movie.douban.com/top250")
time.sleep(0.5)
soup = BeautifulSoup(html, "html.parser")
print("解析到条数:", len(soup.select("ol.grid_view li")))
