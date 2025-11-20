import xml.etree.ElementTree as ET
# 建立根節點
root = ET.Element("students")
# 建立第一個子節點 student
student1 = ET.SubElement(root, "student")
student1.set("id", "001")  # 加入屬性
ET.SubElement(student1, "name").text = "Alice"                #在student1下建立name子節點
ET.SubElement(student1, "age").text = "20"                    #在student1下建立age子節點
ET.SubElement(student1, "major").text = "Computer Science"   #在student1下建立major子節點
# 建立第二個子節點 student
student2 = ET.SubElement(root, "student")
student2.set("id", "002")
ET.SubElement(student2, "name").text = "Bob"
ET.SubElement(student2, "age").text = "22"
ET.SubElement(student2, "major").text = "Data Science"
# 生成 XML 樹
tree = ET.ElementTree(root)
# 儲存成檔案
tree.write("BigData/2025-9-16/students.xml", encoding="utf-8", xml_declaration=True)
print("XML 檔案已建立:students.xml")