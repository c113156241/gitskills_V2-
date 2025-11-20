import pickle

# 1. 建立測試資料
data = {"name": "Alice", "age": 30}

# 2. 使用 pickle.dump() 寫入檔案
with open('BigData/test.pkl', 'wb') as f:
    pickle.dump(data, f)

print("=== 方法1: pickle.load() ===")
# 3. 使用 pickle.load() 直接讀取
with open('BigData/test.pkl', 'rb') as f:
    loaded_data = pickle.load(f)
    print(f"資料類型: {type(loaded_data)}")
    print(f"資料內容: {loaded_data}")

print("\n=== 方法2: 先讀取bytes,再用pickle.loads() ===")
# 4. 先讀取為bytes，再用pickle.loads()
with open('BigData/test.pkl', 'rb') as f:
    binary_data = f.read()  # 讀取為 bytes
    print(f"二進制資料類型: {type(binary_data)}")
    print(f"二進制資料內容: {binary_data}")
    print(f"二進制資料長度: {len(binary_data)} bytes")
    
    # 將bytes轉換回Python物件
    restored_data = pickle.loads(binary_data)
    print(f"還原後類型: {type(restored_data)}")
    print(f"還原後內容: {restored_data}")

print("\n=== bytes 特性示範 ===")
# 5. 展示bytes的特性
sample_bytes = b"Hello World"
print(f"bytes物件: {sample_bytes}")
print(f"bytes長度: {len(sample_bytes)}")
print(f"第一個位元組: {sample_bytes[0]} (ASCII: {chr(sample_bytes[0])})")
print(f"切片: {sample_bytes[0:5]}")

# 6. 字串與bytes的轉換
text = "Python程式設計"
text_bytes = text.encode('utf-8')  # 字串 → bytes
restored_text = text_bytes.decode('utf-8')  # bytes → 字串

print(f"\n原始字串: {text}")
print(f"轉為bytes: {text_bytes}")
print(f"還原字串: {restored_text}")