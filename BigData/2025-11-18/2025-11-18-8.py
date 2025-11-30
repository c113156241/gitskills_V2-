import requests
import json
# 資訊來源：
# 綠色生活資訊平台：https://greenlifestyle.moenv.gov.tw/
# 綠色餐廳清單 API：
# 預設連結：https://greenliving.moenv.gov.tw/newPublic/APIs/Restaurant4
# 分頁連結：https://greenliving.moenv.gov.tw/newPublic/APIs/Restaurant4/1
# 請求網址（第 1 頁資料）
url = "https://greenliving.moenv.gov.tw/newPublic/APIs/Restaurant4/1"
# 發送 GET 請求
res = requests.get(url)
# 確認 HTTP 狀態碼（200 表示成功）
print("HTTP 狀態碼：", res.status_code)
print("=" * 50)
# 解析 JSON（兩種寫法都可以）
obj = res.json()  # 或 json.loads(res.text)
# 輸出主要節點資訊
print(f"Result：{obj['Result']}")
print(f"RowsCount：{obj['RowsCount']}")
print(f"PageIndex：{obj['PageIndex']}")
print("=" * 50)
# 輸出部分詳細資料

for o in obj["Detail"]:
    print(f"Id：{o['Id']}")
    print(f"Name：{o['Name']}")
    print(f"Address：{o['Address']}")
    print(f"Latitude：{o['Latitude']}")
    print(f"Longitude：{o['Longitude']}")
    print(f"ImgByte：{o['ImgByte'][:30]}...")  # 圖片以 Base64 表示，僅顯示前 30 字
    print("-" * 50)