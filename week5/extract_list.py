from bs4 import BeautifulSoup

html = """
<ol class="grid_view">
  <li><div class="info">
    <span class="title">肖申克的救赎</span>
    <span class="rating_num">9.7</span>
    <span class="year">(1994)</span>
  </div></li>
  <li><div class="info">
    <span class="title">霸王别姬</span>
    <span class="rating_num">9.6</span>
    <span class="year">(1993)</span>
  </div></li>
</ol>
"""
soup = BeautifulSoup(html, "html.parser")
movies = []
for item in soup.select("ol.grid_view li"):
    title = item.select_one(".title").get_text(strip=True)
    rating = item.select_one(".rating_num").get_text(strip=True)
    year = item.select_one(".year").get_text(strip=True).strip("()")
    movies.append({"title": title, "rating": rating, "year": year})
print("条数:", len(movies))
for m in movies:
    print(f"{m['title']} ({m['year']}) 评分 {m['rating']}")
