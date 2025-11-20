import sqlite3
#update
conn = sqlite3.connect('BigData/2025-9-23/example.db')#連結資料庫
cursor = conn.cursor()#啟用游標
print('Opened database successfully')
#更新home欄位裡id是4的color成"白"
cursor.execute('UPDATE home set color = "白" where id = "4" ')
#顯示更新幾筆
print("Total number of rows updated :", conn.total_changes)
#顯示
cursor = conn.execute("SELECT id, name, car, color from home")
for row in cursor:
    print('id = ', row[0])
    print('name = ', row[1])
    print('car =', row[2])
    print('color = ', row[3], '\n')

conn.commit()#執行sql語法
print('Operation done successfully')
cursor.close()#關閉游標
conn.close()#關閉連結
