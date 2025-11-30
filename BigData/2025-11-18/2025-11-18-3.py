import re 
text = "手機號碼：0911111111, 0922222222, 0933333333"
# 定義正則表達式
pattern = r'\d{10}'
# search() 只會匹配第一個結果
match = re.search(pattern, text)
if match:
    print("找到的號碼：", match.group())
regex04 = r'[a-zA-Z]([12])\d{8}'
# 測試字串：包含兩組身分證字號
string04 = "A123456789, S299888777"
match04 = re.search(regex04, string04)
# 顯示搜尋結果
print(match04)        # 會回傳 Match 物件（若有匹配）
print(match04[0])     # 取出整段匹配到的字串
print(match04[1])     # 取出第一個群組的內容（即 ( ) 中的部分）

