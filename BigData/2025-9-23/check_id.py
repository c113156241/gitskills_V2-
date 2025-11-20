import sqlite3

print("=== 檢查資料庫內容和ID問題 ===\n")

# 連接到實際的資料庫
try:
    conn = sqlite3.connect('example.db')
    cursor = conn.cursor()
    print("✓ 成功連接到 example.db")
    
    # 1. 檢查資料表結構
    print("\n1. 檢查 away 資料表結構:")
    cursor.execute("PRAGMA table_info(away)")
    columns = cursor.fetchall()
    if columns:
        for i, col in enumerate(columns):
            print(f"  欄位{i}: {col[1]} ({col[2]})")
    else:
        print("  away 資料表不存在或無欄位")
    
    print("\n2. 檢查 home 資料表結構:")
    cursor.execute("PRAGMA table_info(home)")
    columns = cursor.fetchall()
    if columns:
        for i, col in enumerate(columns):
            print(f"  欄位{i}: {col[1]} ({col[2]})")
    else:
        print("  home 資料表不存在或無欄位")
    
    # 2. 查看 away 資料表內容
    print("\n3. away 資料表內容 (詳細分析):")
    cursor.execute("SELECT * FROM away")
    rows = cursor.fetchall()
    if rows:
        for i, row in enumerate(rows):
            print(f"  第{i+1}筆資料: {row}")
            print(f"    -> ID值: {row[0]} (類型: {type(row[0])})")
            print(f"    -> 姓名: {row[1]}")
            print(f"    -> 車款: {row[2]}")
            print(f"    -> 顏色: {row[3]}")
    else:
        print("  away 資料表沒有資料")
    
    # 3. 查看 home 資料表內容  
    print("\n4. home 資料表內容 (詳細分析):")
    cursor.execute("SELECT * FROM home")
    rows = cursor.fetchall()
    if rows:
        for i, row in enumerate(rows):
            print(f"  第{i+1}筆資料: {row}")
            print(f"    -> ID值: {row[0]} (類型: {type(row[0])})")
            print(f"    -> 姓名: {row[1]}")
            print(f"    -> 車款: {row[2]}")
            print(f"    -> 顏色: {row[3]}")
    else:
        print("  home 資料表沒有資料")
    
    # 4. 單獨查詢 ID 欄位
    print("\n5. 單獨查詢所有 ID:")
    cursor.execute("SELECT id FROM away")
    away_ids = cursor.fetchall()
    print(f"  away 資料表的 ID: {[row[0] for row in away_ids]}")
    
    cursor.execute("SELECT id FROM home") 
    home_ids = cursor.fetchall()
    print(f"  home 資料表的 ID: {[row[0] for row in home_ids]}")
    
    # 5. 模擬原程式的輸出格式
    print("\n6. 原程式輸出格式模擬:")
    print("away資料表:")
    cursor.execute("SELECT * FROM away")
    for row in cursor:
        print(row)  # 這就是原程式的輸出方式
    
    print("home資料表:")
    cursor.execute("SELECT * FROM home")
    for row in cursor:
        print(row)  # 這就是原程式的輸出方式
        
    cursor.close()
    conn.close()
    
except sqlite3.Error as e:
    print(f"資料庫錯誤: {e}")
except FileNotFoundError:
    print("找不到 example.db 檔案，可能需要先執行建立資料庫的程式")

print("\n" + "="*60)
print("分析結論:")
print("1. 如果看到 (1, '藤原拓海', 'TOYOTA AE86', '熊貓')") 
print("   第一個數字 '1' 就是 ID")
print("2. 如果沒有看到任何輸出，可能是:")
print("   - 資料庫檔案不存在")
print("   - 資料表沒有建立")
print("   - 資料表沒有資料")
print("3. ID 確實會顯示在每個 tuple 的第一個位置")