import sqlite3
#DELETE
conn = sqlite3.connect('BigData/2025-9-23/example.db')#連結資料庫
cursor = conn.cursor()#啟用游標
print('Opened database successfully')
#刪除name=’星野好造’
cursor.execute('DELETE from home where name = "星野好造";')
conn.commit()#執行sql語法
print( "Operation done successfully")
cursor.close()#關閉游標
conn.close()#關閉連結