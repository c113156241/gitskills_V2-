import requests
my_headers = {
'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/99.0.4844.82 Safari/537.36'
} 
# 將自訂標頭加入 GET 請求中 
res = requests.get('https://httpbin.org/get', headers = my_headers) 
#顯示伺服器回傳結果
print(res.text)