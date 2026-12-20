from bs4 import BeautifulSoup

html = """
<html><body>
<div class="item">
  <span class="title">肖申克的救赎</span>
  <span class="rating_num">9.7</span>
</div>
<div class="item">
  <span class="title">霸王别姬</span>
  <span class="rating_num">9.6</span>
</div>
</body></html>
"""
soup = BeautifulSoup(html, "html.parser")
#  print("第一个标题:", soup.find("span", class_="title").get_text(strip=True))
print("第一个标题:", soup.select_one(".title").get_text(strip=True))
#  print("第一个标题:", soup.find("span", class_="rating_num").get_text(strip=True))
print("第一个评分:", soup.select_one(".rating_num").get_text(strip=True))
for item in soup.select(".item"):
    t = item.select_one(".title").get_text(strip=True)
    r = item.select_one(".rating_num").get_text(strip=True)
    print(f"{t}: {r}")
# for item in soup.find_all("div", class_="item"):
#      t = item.find("span", class_="title").get_text(strip=True)
#      r = item.find("span", class_="rating_num").get_text(strip=True)
#      print(f"{t}: {r}")