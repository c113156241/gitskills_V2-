from abc import ABC

print("=== 為什麼是 'truck delivering stuff' 而不是 pass？ ===\n")

print("1. 程式執行流程追蹤")
print("="*60)

# 重建程式結構來追蹤執行流程
class Logistics(ABC):
    def __init__(self):
        print("📍 步驟1: Logistics.__init__() 開始執行")
        print("📍 步驟2: 呼叫 self.factory_method()")
        self.product = self.factory_method()
        print(f"📍 步驟3: factory_method() 回傳 {type(self.product).__name__} 物件")
    
    def factory_method(self):
        print("📍 這是 Logistics 的 factory_method (會被子類覆蓋)")
        pass
    
    def run_delivery(self):
        print("📍 步驟4: run_delivery() 開始執行")
        print("Running some complex operations")
        print("📍 步驟5: 呼叫 self.product.deliver()")        
        self.product.deliver()
        print("📍 步驟6: run_delivery() 執行完成")

class Transport(ABC):
    def deliver(self):
        print("📍 這是 Transport 的 deliver (會被子類覆蓋)")
        pass

class Truck(Transport):
    def deliver(self):
        print("📍 這是 Truck 的 deliver (實際執行的方法)")
        print("truck delivering stuff")

class Ship(Transport):
    def deliver(self):
        print("📍 這是 Ship 的 deliver")
        print("ship delivering stuff")

class RoadLogistics(Logistics):
    def factory_method(self):
        print("📍 這是 RoadLogistics 的 factory_method (覆蓋父類)")
        return Truck()

class SeaLogistics(Logistics):
    def factory_method(self):
        print("📍 這是 SeaLogistics 的 factory_method (覆蓋父類)")
        return Ship()

print("\n執行過程追蹤:")
print("-" * 40)
logistics = RoadLogistics()
print()
logistics.run_delivery()

print("\n" + "="*60)
print("2. 關鍵概念：方法覆蓋 (Method Override)")
print()

print("Python 的方法解析順序 (MRO - Method Resolution Order):")
print("   當呼叫方法時，Python 會從子類開始往上找")
print("   找到第一個實現的方法就執行，不會執行父類的同名方法")

print()
print("在我們的例子中:")
print("   Transport.deliver() 有 pass (父類)")
print("   Truck.deliver() 有具體實現 (子類)")
print("   → Python 執行 Truck.deliver()，忽略 Transport.deliver()")

print()

print("="*60)
print("3. 為什麼不會執行 pass？")
print()

print("誤解：以為會執行 Transport 的 deliver() 方法")
print("   class Transport(ABC):")
print("       def deliver(self):")
print("           pass  # 以為會執行這裡")
print()

print("實際：執行的是 Truck 的 deliver() 方法")
print("   class Truck(Transport):")
print("       def deliver(self):")
print("           print('truck delivering stuff')  # 實際執行這裡")

print()

print("="*60)
print("4. 方法覆蓋的詳細說明")
print()

# 示範方法覆蓋
class Parent:
    def say_hello(self):
        print("Parent: Hello!")

class Child(Parent):
    def say_hello(self):  # 覆蓋父類方法
        print("Child: Hi there!")

print("方法覆蓋示範:")
parent = Parent()
child = Child()

print("   父類物件:")
parent.say_hello()

print("   子類物件:")
child.say_hello()  # 不會執行父類的 say_hello

print()
print("   → 子類的方法完全取代父類的方法")

print()

print("="*60)
print("5. 如果想要執行父類方法怎麼辦？")
print()

class ChildWithSuper(Parent):
    def say_hello(self):
        super().say_hello()  # 呼叫父類方法
        print("Child: And also hi!")

print("使用 super() 呼叫父類方法:")
child_with_super = ChildWithSuper()
child_with_super.say_hello()

print()

print("="*60)
print("6. 原程式的執行路徑圖解")
print()

print("物件創建過程:")
print("   logistics = RoadLogistics()")
print("   ↓")
print("   RoadLogistics.__init__() (繼承自 Logistics)")
print("   ↓")  
print("   self.product = self.factory_method()")
print("   ↓")
print("   RoadLogistics.factory_method() (覆蓋父類)")
print("   ↓")
print("   return Truck()")
print("   ↓")
print("   self.product = Truck() 物件")

print()
print("呼叫 run_delivery() 過程:")
print("   logistics.run_delivery()")
print("   ↓")
print("   Logistics.run_delivery() (父類方法)")
print("   ↓")
print("   self.product.deliver()")
print("   ↓")
print("   Truck.deliver() (覆蓋 Transport.deliver())")
print("   ↓")
print("   print('truck delivering stuff')")

print()

print("="*60)
print("7. 不同場景的測試")
print()

print("測試1: RoadLogistics")
road = RoadLogistics()
print("建立完成，product 類型:", type(road.product).__name__)
road.run_delivery()

print()
print("測試2: SeaLogistics")  
sea = SeaLogistics()
print("建立完成，product 類型:", type(sea.product).__name__)
sea.run_delivery()

print()

print("="*60)
print("8. 如果 Truck 沒有覆蓋 deliver() 會怎樣？")
print()

class BrokenTruck(Transport):
    # 沒有實現 deliver() 方法
    pass

class BrokenRoadLogistics(Logistics):
    def factory_method(self):
        return BrokenTruck()

print("測試沒有覆蓋 deliver() 的情況:")
try:
    broken = BrokenRoadLogistics()
    print("建立完成，product 類型:", type(broken.product).__name__)
    broken.run_delivery()
except Exception as e:
    print(f"可能的問題: {e}")

# BrokenTruck 會繼承 Transport 的 deliver()，執行 pass
broken_truck = BrokenTruck()
print("直接呼叫 BrokenTruck.deliver():")
broken_truck.deliver()  # 這會執行 Transport 的 deliver()，也就是 pass
print("執行完成 (pass 不會有輸出)")

print()

print("="*60)
print("9. 總結")
print()
print("🎯 為什麼是 'truck delivering stuff'：")
print("   1️⃣ RoadLogistics.factory_method() 建立 Truck 物件")
print("   2️⃣ Truck.deliver() 覆蓋了 Transport.deliver()")  
print("   3️⃣ Python 執行子類方法，不執行父類的 pass")
print("   4️⃣ 所以輸出 'truck delivering stuff'")
print()
print("🔑 關鍵概念：")
print("   📝 方法覆蓋：子類方法完全取代父類方法")
print("   🔍 方法解析：Python 從子類開始往上找方法")
print("   ✅ 多型效果：同樣的呼叫，不同的實現")
print()
print("💡 記憶要點：")
print("   子類的方法會「遮蔽」父類的同名方法！")