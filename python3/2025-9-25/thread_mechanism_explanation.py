# 解釋 start() 與 run() 的關係
import threading
import time

print("=" * 60)
print("為什麼 start() 會觸發 run() 方法？")
print("=" * 60)

print("\n🔍 重點解析:")
print("─" * 40)
print("• 我們呼叫的是 my_entity.start()")
print("• 但實際執行的是 run() 方法")
print("• 這是 Python threading 模組的設計機制")

print("\n📋 Thread 類別的工作原理:")
print("─" * 40)

# 模擬 Thread 類別的內部機制
class SimpleThread:
    def __init__(self):
        self.name = "示範執行緒"
    
    def start(self):
        """start() 方法的簡化版本"""
        print(f"   📢 {self.name}: start() 被呼叫")
        print(f"   🔄 {self.name}: 建立新的執行緒")
        print(f"   🚀 {self.name}: 在新執行緒中呼叫 run() 方法")
        
        # 實際上會在新執行緒中呼叫 self.run()
        self.run()  # 這裡是簡化，實際是在新執行緒中執行
    
    def run(self):
        """這個方法會被 start() 自動呼叫"""
        print(f"   ✅ {self.name}: run() 方法被執行了！")

print("\n🎯 示範 1: 簡化的執行緒機制")
print("─" * 40)
demo_thread = SimpleThread()
demo_thread.start()  # 這會自動呼叫 run()

print("\n🎯 示範 2: 真實的 Threading 執行")
print("─" * 40)

class DemoThread(threading.Thread):
    def __init__(self, thread_id):
        super().__init__()
        self.thread_id = thread_id
        print(f"   🏗️ 建立執行緒 {thread_id}")
    
    def run(self):
        """這個方法會被 start() 自動在新執行緒中呼叫"""
        print(f"   🏃 執行緒 {self.thread_id} 的 run() 開始執行")
        print(f"   💭 執行緒 {self.thread_id}: 我正在新的執行緒中運行")
        time.sleep(1)
        print(f"   ✅ 執行緒 {self.thread_id} 的 run() 執行完成")

# 建立和啟動執行緒
for i in range(2):
    thread = DemoThread(i)
    print(f"⚡ 呼叫執行緒 {i} 的 start() 方法")
    thread.start()  # 這會自動在新執行緒中呼叫 run()

print("\n🔄 等待所有執行緒完成...")
time.sleep(2)

print("\n📖 Threading 模組的設計邏輯:")
print("─" * 50)
print("""
1. Thread 類別定義了執行緒的標準介面
2. start() 方法負責：
   • 建立新的作業系統執行緒
   • 在新執行緒中呼叫 run() 方法
   • 處理執行緒的生命週期管理

3. run() 方法負責：
   • 定義執行緒要執行的具體工作
   • 這是我們需要重寫 (override) 的方法

4. 為什麼不直接呼叫 run()？
   • 直接呼叫 run() 會在當前執行緒中執行
   • 呼叫 start() 才會建立新執行緒
""")

print("\n🧪 實驗：直接呼叫 run() vs 呼叫 start()")
print("─" * 50)

class TestThread(threading.Thread):
    def __init__(self, method_type):
        super().__init__()
        self.method_type = method_type
    
    def run(self):
        thread_name = threading.current_thread().name
        print(f"   📍 {self.method_type}: 執行緒名稱 = {thread_name}")

print("直接呼叫 run() 方法:")
test1 = TestThread("直接 run()")
test1.run()  # 在主執行緒中執行

print("\n呼叫 start() 方法:")
test2 = TestThread("透過 start()")
test2.start()  # 在新執行緒中執行
test2.join()  # 等待執行緒完成

print("\n🎯 回到原程式碼:")
print("─" * 40)
print("原程式碼中：")
print("• my_entity.start() ← 我們呼叫這個")
print("• def run(self): ← 但這個方法會被自動執行")
print("• 這就是為什麼 run() 會被執行的原因！")

print("\n💡 關鍵概念:")
print("─" * 40)
print("start() = 啟動執行緒 + 自動呼叫 run()")
print("run()   = 定義執行緒要做的工作")
print("這是物件導向設計中的『模板方法模式』")

print("\n" + "=" * 60)
print("總結：start() 是執行緒的啟動按鈕，run() 是執行內容")
print("=" * 60)