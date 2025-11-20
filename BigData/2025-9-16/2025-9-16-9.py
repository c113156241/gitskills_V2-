import xml.etree.ElementTree as ET
# 解析 XML 檔案
tree = ET.parse("BigData/2025-9-16/student.xml")  #讀取student.xml檔案
root = tree.getroot()# 取得根節點名稱
print("Root tag:", root.tag)  #根節點名稱 標籤
# 逐一讀取 student
for student in root.findall("student"):    #輸出每一筆 student 資料
    name = student.find("name").text
    age = student.find("age").text
    score = student.find("score").text
    print(f"姓名:{name}, 年齡:{age}, 分數:{score}")