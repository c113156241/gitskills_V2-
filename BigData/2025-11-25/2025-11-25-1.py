from lxml import html  # 正確：使用 lxml.html
import requests
# 以 requests 取得「網頁原始碼」
url = "https://example.com"
resp = requests.get(url, timeout=10)
resp.encoding = resp.apparent_encoding  # 盡量用正確編碼
page = resp.text
# 轉成可供 XPath 查詢的樹
selector = html.fromstring(page)
# 依規則撰寫 XPath 語句
info = selector.xpath('一段XPath語句')
print(info)
print(type(info))  # info 的型態

