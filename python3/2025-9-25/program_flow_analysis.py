# 程式運轉流程詳細分析
import threading
import time
from datetime import datetime

print("=" * 60)
print("程式碼運轉流程分析")
print("=" * 60)

print("\n🔄 Step 1: 程式啟動流程")
print("─" * 40)
print("1. 匯入模組: threading, time")
print("2. 定義 Singleton 基底類別")
print("3. 定義 Bus 匯流排類別 (繼承 Singleton)")
print("4. 定義 VisitEntity 執行緒類別")
print("5. 進入 main 區塊執行")

print("\n🏗️ Step 2: 類別結構分析")
print("─" * 40)

# 重新實作相同的類別來示範
class Singleton(object):
    def __new__(cls, *args, **kw):
        print(f"   📝 Singleton.__new__ 被呼叫: {cls.__name__}")
        if not hasattr(cls, "_instance"):
            print(f"   ✨ 第一次建立 {cls.__name__} 實例")
            orig = super(Singleton, cls)
            cls._instance = orig.__new__(cls)
        else:
            print(f"   🔄 返回現有的 {cls.__name__} 實例")
        return cls._instance

class Bus(Singleton):
    lock = threading.RLock()
    
    def __init__(self):
        if not hasattr(self, 'initialized'):
            print("   🚌 Bus 初始化完成")
            self.initialized = True
    
    def SendData(self, data):
        thread_name = threading.current_thread().name
        print(f"   📡 [{thread_name}] 嘗試獲取鎖定...")
        
        with self.lock:  # 自動 acquire() / release()
            print(f"   🔒 [{thread_name}] 獲得鎖定，開始發送資料")
            print(f"   ⏳ [{thread_name}] 模擬 3 秒耗時操作...")
            time.sleep(3)  # 模擬耗時操作
            print(f"   📤 [{thread_name}] Sending Signal Data... {data}")
            print(f"   🔓 [{thread_name}] 釋放鎖定")

class VisitEntity(threading.Thread):
    def __init__(self, name):
        super().__init__()
        self.name = name
        self.my_bus = None
        print(f"   👤 建立 VisitEntity: {name}")
    
    def run(self):
        print(f"   🏃 [{self.name}] 執行緒開始運行")
        print(f"   🚌 [{self.name}] 嘗試取得 Bus 實例")
        self.my_bus = Bus()
        print(f"   📞 [{self.name}] 呼叫 SendData 方法")
        self.my_bus.SendData(self.name)
        print(f"   ✅ [{self.name}] 執行緒完成工作")

print("Singleton 類別:")
print("• 確保只有一個實例存在")
print("• 使用 __new__ 方法控制物件建立")
print("• 第一次建立時才真正建立實例，之後都返回相同實例")

print("\nBus 類別:")
print("• 繼承 Singleton，確保全域只有一個匯流排")
print("• 使用 RLock (可重入鎖) 控制資料發送")
print("• SendData 方法模擬發送資料的耗時操作")

print("\nVisitEntity 類別:")
print("• 繼承 threading.Thread，每個實例都是一個執行緒")
print("• run 方法定義執行緒要執行的工作")
print("• 每個執行緒都會取得 Bus 實例並發送資料")

print("\n⚡ Step 3: 執行流程模擬")
print("─" * 40)

print("開始執行 main 區塊...")

# 模擬 main 執行流程
if True:  # 模擬 if __name__ == "__main__":
    threads = []
    
    for i in range(3):
        print(f"\n🔄 迴圈 {i}: 建立 Entity_{i}")
        print(f"Entity {i} begin to run...")
        
        # 建立執行緒
        my_entity = VisitEntity(f"Entity_{i}")
        threads.append(my_entity)
        
        print(f"   🚀 啟動執行緒 Entity_{i}")
        my_entity.start()
        
        # 稍微延遲，讓輸出更清楚
        time.sleep(0.1)

    print("\n⏳ 等待所有執行緒完成...")
    
    # 等待所有執行緒完成
    for thread in threads:
        thread.join()

print("\n📊 Step 4: 執行結果分析")
print("─" * 40)
print("執行特點:")
print("1. 🏗️  三個執行緒幾乎同時啟動")
print("2. 🚌 所有執行緒共享同一個 Bus 實例 (單例模式)")
print("3. 🔒 RLock 確保同一時間只有一個執行緒能發送資料")
print("4. ⏰ 每次發送資料需要 3 秒，所以總共約需 9 秒")
print("5. 📤 資料按執行緒取得鎖定的順序依序發送")

print("\n🧠 Step 5: 關鍵概念理解")
print("─" * 40)
print("多執行緒並行 vs 序列化存取:")
print("• 執行緒建立是並行的 (同時)")
print("• 但資料發送是序列化的 (排隊)")
print("• 這就是執行緒同步的目的")

print("\n單例模式的作用:")
print("• 確保系統中只有一個匯流排")
print("• 所有執行緒共享同一個通訊管道")
print("• 避免資源浪費和衝突")

print("\nRLock 的必要性:")
print("• 防止多個執行緒同時存取匯流排")
print("• 避免資料傳輸衝突")
print("• 確保資料完整性")

print("\n" + "=" * 60)
print("分析完成！")
print("=" * 60)