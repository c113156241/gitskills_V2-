import pickle
# 要儲存的物件
data = {"name": "Alice", "age": 30, "languages": ["Python", "C++", "Java"]}
# 打開檔案，以二進制寫入模式（wb）
with open("BigData/data.pkl", "wb") as file:
    pickle.dump(data, file)
print("資料已序列化並儲存到檔案 BigData/data.pkl")
# 打開檔案，以二進制讀取模式（rb）
with open("BigData/data.pkl", "rb") as file:
    loaded_data = pickle.load(file)   #pickle 無法防範惡意數據，因此不要反序列化pickle.load不受信任的來源的數據
print("從檔案中還原的資料：", loaded_data)