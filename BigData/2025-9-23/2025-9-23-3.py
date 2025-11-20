import sqlite3
#insert
conn = sqlite3.connect('BigData/2025-9-23/example.db')#連結資料庫
cursor = conn.cursor()#啟用游標
print('Opened database successfully')
#匯入資料至away資料表
cursor.execute("INSERT INTO away (id,name,car,color) \
VALUES (001, '藤原拓海', 'TOYOTA AE86', '熊貓' )")
cursor.execute("INSERT INTO away (id,name,car,color) \
VALUES (002, '高橋涼介','MAZDA RX-7','白' )")
cursor.execute("INSERT INTO away (id,name,car,color) \
VALUES (003, '高橋啟介','MAZDA RX-7','黃' )")
#匯入資料至home資料表
cursor.execute("INSERT INTO home (id,name,car,color) \
VALUES (004, '二宮大輝','Honda K9','黃' )")
cursor.execute("INSERT INTO home (id,name,car,color) \
VALUES (005, '星野好造','Nissan GT-R R32','深黃' )")
cursor.execute("INSERT INTO home (id,name,car,color) \
VALUES (006, '乾信司','TOYOTA AE86','熊貓' )")
conn.commit()#執行sql語法
print('Records created successfully')
cursor.close()#關閉游標
conn.close()#關閉連結