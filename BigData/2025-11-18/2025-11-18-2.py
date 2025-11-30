import re
text = "<title>Python入門</title><title>正則表達式教學</title>"
# 使用使用 (.*?) 表示非貪婪匹配
pattern = r"<title>(.*?)</title>"
result = re.findall(pattern, text)
print(result)