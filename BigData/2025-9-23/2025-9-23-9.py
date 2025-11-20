import sqlite3
import pandas as pd
conn = sqlite3.connect('BigData/2025-9-23/example.db')#連結資料庫
cursor = conn.cursor()#啟用游標
print('Opened database successfully')
# 執行SQL查詢
cursor.execute("SELECT id, name, car, color FROM home") 
# 取出查詢結果
rows = cursor.fetchall()
#匯入至pandas
df = pd.DataFrame(rows, columns= ['id', 'name', 'car', 'color'])
print(df,'\n')
#匯入至.csv
df.to_csv (r'BigData/2025-9-23/drift_home.csv', index = False, header=True, encoding='utf-8-sig')
print('Operation done successfully')
cursor.close()#關閉游標
conn.close()#關閉連結