import requests
my_cookies = { 
"first_cookie": "hello", 
"second_cookie": "world" 
} 
# 將 cookie 加入 GET 請求 
res = requests.get('https://httpbin.org/get', cookies = my_cookies) 
# 顯示伺服器回傳結果（httpbin 會幫你回傳你送出的資訊）
print(res.text)