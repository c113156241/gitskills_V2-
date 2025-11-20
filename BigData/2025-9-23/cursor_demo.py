import sqlite3

print("=== Cursor 游標詳解 ===\n")

# 1. 什麼是 Cursor？
print("1. 什麼是 Cursor（游標）？")
print("- Cursor 是資料庫操作的「控制器」")
print("- 就像滑鼠游標一樣，指向當前操作的位置")
print("- 負責執行 SQL 語句和管理查詢結果")
print()

# 2. Cursor 的建立過程
print("2. Cursor 的建立過程")
conn = sqlite3.connect(':memory:')  # 使用記憶體資料庫做示範
print("步驟1: 建立資料庫連線 - conn = sqlite3.connect()")
cursor = conn.cursor()
print("步驟2: 建立游標 - cursor = conn.cursor()")
print(f"游標類型: {type(cursor)}")
print()

# 3. Cursor 的主要功能
print("3. Cursor 的主要功能")

# 功能1: 執行 SQL 語句
print("\n功能1: 執行 SQL 語句")
cursor.execute('''CREATE TABLE demo 
                 (id INTEGER, name TEXT, score INTEGER)''')
print("✓ 建立資料表")

# 功能2: 插入資料
print("\n功能2: 插入資料")
cursor.execute("INSERT INTO demo VALUES (1, 'Alice', 85)")
cursor.execute("INSERT INTO demo VALUES (2, 'Bob', 92)")
cursor.execute("INSERT INTO demo VALUES (3, 'Charlie', 78)")
print("✓ 插入了3筆資料")

# 功能3: 查詢資料
print("\n功能3: 查詢資料")
cursor.execute("SELECT * FROM demo")
results = cursor.fetchall()
print("查詢結果:")
for row in results:
    print(f"  {row}")

# 功能4: 取得單筆資料
print("\n功能4: 取得特定資料")
cursor.execute("SELECT name, score FROM demo WHERE score > 80")
print("分數大於80的學生:")
while True:
    row = cursor.fetchone()  # 一次取一筆
    if row is None:
        break
    print(f"  姓名: {row[0]}, 分數: {row[1]}")

print("\n" + "="*50)

# 4. 為什麼需要 Cursor？
print("4. 為什麼需要 Cursor？")
print()

print("原因1: 資源管理")
print("- 資料庫連線是昂貴的資源")
print("- Cursor 幫助管理查詢的狀態和結果")
print()

print("原因2: 查詢結果控制")
print("- 可以逐筆處理大量資料，避免記憶體不足")
print("- 支援 fetchone(), fetchmany(), fetchall() 等方法")
print()

print("原因3: SQL 語句執行")
print("- 所有 SQL 語句都必須透過 Cursor 執行")
print("- 提供參數化查詢，防止 SQL 注入攻擊")
print()

# 5. Cursor 的完整生命週期
print("5. Cursor 的完整生命週期示範")

# 示範參數化查詢（安全做法）
print("\n參數化查詢示範（防止 SQL 注入）:")
name_to_find = "Alice"
cursor.execute("SELECT * FROM demo WHERE name = ?", (name_to_find,))
result = cursor.fetchone()
print(f"找到學生: {result}")

# 6. 關閉資源的重要性
print("\n6. 資源清理")
print("關閉游標和連線...")
cursor.close()
conn.close()
print("✓ 資源已正確釋放")

print("\n" + "="*50)

# 7. 在原程式中的應用
print("7. 在您的程式中的應用")
print()
print("cursor = conn.cursor()  # 建立操作工具")
print("cursor.execute('INSERT...')  # 執行插入語句") 
print("conn.commit()  # 確認交易")
print("cursor.close()  # 關閉游標")
print()
print("如果沒有 cursor，就無法執行任何 SQL 語句！")

print("\n=== 類比說明 ===")
print("資料庫連線 (conn) = 電話線")
print("游標 (cursor) = 電話機")
print("沒有電話機，就算有電話線也無法通話")
print("沒有游標，就算有資料庫連線也無法操作資料庫")