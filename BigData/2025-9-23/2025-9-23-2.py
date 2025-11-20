import sqlite3
#creat table
conn = sqlite3.connect('BigData/2025-9-23/example.db')#連結資料庫
print ('Opened database successfully')
cursor = conn.cursor()#啟用游標
#設定away資料表
cursor.execute('''CREATE TABLE IF NOT EXISTS away        
(id INT PRIMARY KEY NOT NULL,
name varchar(8) NOT NULL,
car varchar(30) NOT NULL,
color varchar(10) NOT NULL);''')
print ('Table away created successfully')
#設定home資料表
cursor.execute('''CREATE TABLE IF NOT EXISTS home    
(id INT PRIMARY KEY NOT NULL,
name varchar(8) NOT NULL,
car varchar(30) NOT NULL,
color varchar(10) NOT NULL);''')
print ('Table home created successfully')
conn.commit()#執行sql語法
cursor.close()#關閉游標
conn.close()#關閉連結