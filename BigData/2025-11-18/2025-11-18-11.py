import requests
from multiprocessing.dummy import Pool
def fetch_page(url):
    res = requests.get(url, timeout=5)
    return f"{url} 狀態碼：{res.status_code}"
urls = [
"https://httpbin.org/get",
"https://httpbin.org/uuid",
"https://httpbin.org/headers",
]
with Pool(3) as pool:
    results = pool.map(fetch_page, urls)

for r in results:
    print(r)