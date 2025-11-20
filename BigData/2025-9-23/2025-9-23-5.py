import sqlite3
#search
conn = sqlite3.connect('BigData/2025-9-23/example.db')#連結資料庫
cursor = conn.cursor()#啟用游標
print('Opened database successfully','\n')
#搜尋id, name, car, color欄位且在color是"黃"的
cursor = cursor.execute('SELECT id, name, car, color from home where color="黃"')
#顯示
for row in cursor:
    print('id = ', row[0])
    print('name = ', row[1])
    print('car = ', row[2])
    print('color = ', row[3], '\n')
conn.commit()#執行sql語法
print('\n','Operation done successfully')
cursor.close()#關閉游標
conn.close()#關閉連結