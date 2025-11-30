import re
text = "A1 B2 C D3 E"
pattern = r"[A-Z](?=\d)"   # 英文字母後面要接數字
result = re.findall(pattern, text)
print(result)

text = "Email: user1@test.com, contact: admin@mail.com"
pattern = r"(?<=@)\w+"  # 只擷取 @ 符號後的部分
result = re.findall(pattern, text)
print(result)