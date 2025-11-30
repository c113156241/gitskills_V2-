import re
regex02 = r'[0-9]+' 
string02 = "0911111111, 0922222222, 0933333333" 
listMatch02 = re.findall(regex02, string02) 
print(listMatch02) 
print(listMatch02[0]) 
print(listMatch02[2])
text = "溫度25度，濕度80%，風速5m/s"
result = re.findall(r"\d+", text)      #\d=[0-9]
print(result)
text = "請聯絡我們：service@test.com 或 admin123@mail.nkust.edu.tw，謝謝！"
pattern_email = r'[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}'
# 擷取所有電子郵件地址
emails = re.findall(pattern_email, text)
print("找到的電子郵件：", emails)