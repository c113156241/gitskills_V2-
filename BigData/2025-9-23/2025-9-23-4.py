import sqlite3
#search
conn = sqlite3.connect('BigData/2025-9-23/example.db')#連結資料庫
cursor = conn.cursor()#啟用游標
print('Opened database successfully')
#搜尋所有away的欄位資料
print('away資料表:')
cursor = cursor.execute('SELECT * from away')
for row in cursor:
    print(row)
#搜尋所有home的欄位資料
print('home資料表:')
cursor = cursor.execute('SELECT * from home')
#顯示
for row in cursor:
    print(row)
conn.commit()#執行sql語法
print('Operation done successfully')
cursor.close()#關閉游標
conn.close()#關閉連結