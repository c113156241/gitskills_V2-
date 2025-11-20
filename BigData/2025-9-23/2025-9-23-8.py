import sqlite3
import csv
conn = sqlite3.connect('BigData/2025-9-23/example.db')#連結資料庫
cursor = conn.cursor()#啟用游標
print('Opened database successfully')
# 執行SQL查詢
cursor.execute("SELECT id, name, car, color FROM home") 
# 取出查詢結果
rows = cursor.fetchall()
#匯入至pandas
with open('BigData/2025-9-23/drift_home.csv', 'w', newline='', encoding='utf-8-sig') as file:
    writer = csv.writer(file)
    writer.writerow(['id', 'name', 'car', 'color'])  # 寫入標題
    writer.writerows(rows)  # 寫入多行資料


print('Operation done successfully')
cursor.close()#關閉游標
conn.close()#關閉連結