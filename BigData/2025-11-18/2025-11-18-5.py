import requests
# 使用 GET 方式下載普通網頁 
res = requests.get('https://httpbin.org/get') 
# 伺服器回應的狀態碼 
# 參考網頁: https://reurl.cc/2DRpan 
print(res.status_code) # 回傳結果 200 表示成功
print(res.encoding) # 指定回傳資料的編碼 
# 輸出網頁 HTML 原始碼 
print(res.text)
my_params = { 'key1': 'value1', 'key2': 'value2' } # 將 query string 加入 GET 請求中 
res = requests.get('https://httpbin.org/get', params = my_params) # 觀察 URL 
print(res.url) # 輸出網頁 HTML 原始碼 
print(res.text)