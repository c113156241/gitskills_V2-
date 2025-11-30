import requests
import json
# 要傳送的表單資料（字典格式）
my_data = {
'username': 'test_user',
'password': '123456'
}
# 使用 POST 方式傳送請求
res = requests.post('https://httpbin.org/post', data=my_data)
# 檢查狀態碼
print("HTTP 狀態碼：", res.status_code)
print("-" * 60)
print("伺服器回傳原始文字：")
print(res.text)