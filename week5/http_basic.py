import requests

URL = "https://movie.douban.com/top250"
HEADERS = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/158.0.0.0 Safari/537.36 Edg/158.0.0.0"}

def fetch(url, fallback=""):
    try:
        r = requests.get(url, headers=HEADERS, timeout=6)
        print("状态码:", r.status_code)
        if r.status_code == 200:
            return r.text
    except requests.RequestException as e:
        # type(e)得到异常对象的类型，.__name__得到异常对象的类型名称
        print("请求失败:", type(e).__name__)
    # 如果请求失败，则返回 fallback 空字符串
    return fallback

html = fetch(URL, "<html>模拟数据</html>")
print("页面长度:", len(html))
