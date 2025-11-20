# 原程式碼執行流程詳解
import threading
import time

print("=" * 70)
print("原程式碼執行流程：start() → run() 的自動觸發機制")
print("=" * 70)

# 重現原程式碼的執行邏輯
class Singleton(object):
    def __new__(cls, *args, **kw):
        print(f"   🔧 Singleton.__new__ 被呼叫 (類別: {cls.__name__})")
        if not hasattr(cls, "_instance"):
            print(f"   ✨ 建立 {cls.__name__} 的單例實例")
            orig = super(Singleton, cls)
            cls._instance = orig.__new__(cls, *args, **kw)
        else:
            print(f"   🔄 返回現有的 {cls.__name__} 實例")
        return cls._instance

class Bus(Singleton):
    lock = threading.RLock()
    
    def SendData(self, data):
        thread_name = threading.current_thread().name
        print(f"   📡 [{thread_name}] SendData() 被呼叫，資料: {data}")
        
        with self.lock:
            print(f"   🔒 [{thread_name}] 獲得鎖定，開始發送")
            time.sleep(1)  # 縮短時間以便觀察
            print(f"   📤 [{thread_name}] Sending Signal Data... {data}")
            print(f"   🔓 [{thread_name}] 釋放鎖定")

class VisitEntity(threading.Thread):
    def __init__(self, name):
        super().__init__()
        self.name = name
        self.my_bus = None
        print(f"   👤 VisitEntity.__init__() 被呼叫，名稱: {name}")
        print(f"   🏗️ 執行緒物件建立完成: {name}")
    
    def run(self):
        """
        這個方法會被 start() 自動呼叫！
        注意：我們沒有在 main 中直接呼叫這個方法
        """
        thread_name = threading.current_thread().name
        print(f"   🏃 [{thread_name}] run() 方法開始執行！")
        print(f"   🚌 [{thread_name}] 嘗試取得 Bus 實例")
        
        self.my_bus = Bus()
        
        print(f"   📞 [{thread_name}] 呼叫 SendData 方法")
        self.my_bus.SendData(self.name)
        
        print(f"   ✅ [{thread_name}] run() 方法執行完成")

print("\n🚀 開始執行主程式:")
print("─" * 50)

if True:  # 模擬 if __name__ == "__main__":
    threads = []
    
    for i in range(3):
        print(f"\n📍 迴圈 {i}: 執行 for 迴圈的第 {i} 次")
        print(f"🖨️ 印出: Entity {i} begin to run...")
        
        print(f"🔧 建立 VisitEntity 物件...")
        my_entity = VisitEntity(f"Entity_{i}")
        threads.append(my_entity)
        
        print(f"⚡ 呼叫 my_entity.start() 方法")
        print(f"   ⚠️ 注意：我們沒有呼叫 run()，但 run() 會被執行！")
        
        my_entity.start()  # 這裡會自動觸發 run() 方法
        
        print(f"✨ 執行緒 {i} 已啟動，繼續下一個迴圈...")
        time.sleep(0.1)  # 稍微延遲讓輸出更清楚

    print(f"\n⏳ 主執行緒等待所有子執行緒完成...")
    
    # 等待所有執行緒完成
    for thread in threads:
        thread.join()

print(f"\n🎉 所有執行緒完成！")

print(f"\n" + "=" * 70)
print("關鍵理解點")
print("=" * 70)

print("""
🔍 為什麼沒有呼叫 run() 但 run() 還是執行了？

1. 📋 程式碼中我們寫的：
   my_entity.start()  ← 只呼叫了這個

2. 🔧 Python threading 內部機制：
   start() 方法會：
   • 建立新的作業系統執行緒
   • 在新執行緒中自動呼叫 self.run()
   • 管理執行緒的生命週期

3. 🎯 這就是為什麼：
   • 我們定義了 run() 方法
   • 但從未直接呼叫它
   • 卻看到 run() 裡的程式碼被執行

4. 📖 這是『模板方法模式』：
   • Thread 類別定義了執行緒的標準流程
   • start() 是固定的流程控制
   • run() 是我們自訂的具體實作

5. 🚨 重要區別：
   • 呼叫 run()：在當前執行緒中執行
   • 呼叫 start()：建立新執行緒來執行 run()
""")

print(f"\n💡 簡單記憶法:")
print("─" * 30)
print("start() = 按下執行緒啟動按鈕")
print("run() = 執行緒啟動後要做的事")
print("start() 按鈕會自動執行 run() 裡的內容")