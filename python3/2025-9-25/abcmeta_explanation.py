from abc import ABCMeta, abstractmethod

print("=== metaclass=ABCMeta 詳細解析 ===\n")

print("1. 基本概念")
print("   metaclass=ABCMeta 用來定義「抽象基類」")
print("   作用：強制子類必須實現某些方法")
print("   目的：建立程式碼的標準規範和介面")
print()

print("="*70)
print("2. ABCMeta 的完整意思")
print()
print("   ABC = Abstract Base Class (抽象基類)")
print("   Meta = Metaclass (元類)")
print("   ABCMeta = 用來建立抽象基類的元類")
print()

print("="*70)
print("3. 沒有 metaclass=ABCMeta 會怎樣？")
print()

# 示範沒有抽象基類的情況
print("普通類別（沒有強制限制）:")
class NormalPayment:
    def pay(self, money):
        pass

class BadApplePay(NormalPayment):
    # 忘記實現 pay 方法
    pass

print("   可以建立物件，但沒有 pay 方法的實現")
bad_payment = BadApplePay()
try:
    bad_payment.pay(100)
    print("   執行 pay(100): 沒有任何輸出（有問題！）")
except Exception as e:
    print(f"   錯誤: {e}")

print()

print("="*70)
print("4. 使用 metaclass=ABCMeta 的效果")
print()

# 示範抽象基類
print("抽象基類（有強制限制）:")
class AbstractPayment(metaclass=ABCMeta):
    @abstractmethod
    def pay(self, money):
        pass 

print("   嘗試直接建立抽象類物件:")
try:
    abstract_payment = AbstractPayment()
    print("   成功建立物件")
except TypeError as e:
    print(f"   ❌ 錯誤: {e}")
    print("   → 無法直接建立抽象類的物件！")

print()

print("   建立沒有實現抽象方法的子類:")
try:
    class IncompletePayment(AbstractPayment):
        # 沒有實現 pay 方法
        pass
    
    incomplete = IncompletePayment()
    print("   成功建立子類物件")
except TypeError as e:
    print(f"   ❌ 錯誤: {e}")
    print("   → 必須實現所有抽象方法！")

print()

print("   建立正確實現的子類:")
class GoodPayment(AbstractPayment):
    def pay(self, money):
        print(f"GoodPayment 付款 {money} 元")

good_payment = GoodPayment()
print("   ✅ 成功建立物件")
good_payment.pay(50)          

print()

print("="*70)

print("5. 原程式中的應用分析")#~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~重點
print()

print("原程式結構:")
print("   class Payment(metaclass=ABCMeta):")
print("       @abstractmethod")
print("       def pay(self, money): pass")
print()
print("   效果:")
print("   ✓ Payment 是抽象基類，不能直接建立物件")
print("   ✓ 繼承 Payment 的類必須實現 pay() 方法")
print("   ✓ 確保所有支付方式都有 pay() 方法")

print()

print("="*70)
print("6. 工廠模式中的好處")
print()

# 重建原程式的結構
class Payment(metaclass=ABCMeta):
    @abstractmethod
    def pay(self, money):
        pass

class ApplePay(Payment):
    def pay(self, money):
        print(f"ApplePay {money} 元")

class LinePay(Payment):
    def pay(self, money):
        print(f"LinePay {money} 元")

# 如果忘記實現 pay 方法，會立即發現錯誤
print("好處1: 強制介面一致性")
print("   所有支付方式都必須有 pay() 方法")

print()
print("好處2: 早期錯誤發現")
try:
    class BrokenPay(Payment):
        # 忘記實現 pay 方法
        def wrong_method(self, money):
            print("錯誤的方法名稱")
    
    broken = BrokenPay()  # 這裡就會出錯
except TypeError as e:
    print(f"   立即發現錯誤: {e}")

print()

print("="*70)
print("7. 與普通繼承的比較")
print()

comparison = [
    ("特性", "普通繼承", "抽象基類"),
    ("可直接建立物件", "✅ 可以", "❌ 不可以"),
    ("子類實現方法", "🤷 可選", "✅ 強制"),
    ("錯誤發現時機", "🕐 執行時", "⚡ 建立物件時"),
    ("介面保證", "❓ 不保證", "✅ 保證"),
    ("適用場景", "一般繼承", "設計模式、框架")
]

for row in comparison:
    print(f"   {row[0]:<12} {row[1]:<12} {row[2]}")

print()

print("="*70)
print("8. 實際測試原程式")
print()

class CreatePayment:
    @classmethod
    def create_payment(cls, name):
        if name == "apple pay":
            return ApplePay()
        elif name == "line pay":
            return LinePay()
        else:
            raise TypeError(f"No such payment named {name}")

# 測試工廠模式
print("測試 ApplePay:")
p = CreatePayment()
apple_payment = p.create_payment('apple pay')
apple_payment.pay(200)

print()
print("測試 LinePay:")
line_payment = p.create_payment('line pay')
line_payment.pay(150)

print()

print("="*70)
print("9. metaclass=ABCMeta 總結")
print()
print("🎯 metaclass=ABCMeta 的意思:")
print("   📋 告訴 Python 這個類是「抽象基類」")
print("   🛡️ 強制子類實現標記為 @abstractmethod 的方法") 
print("   🚫 禁止直接建立抽象類的物件")
print("   ✅ 確保程式碼的介面規範和一致性")
print()
print("🏗️ 在設計模式中的價值:")
print("   - 工廠模式：保證產品介面一致")
print("   - 策略模式：保證策略介面統一")  
print("   - 模板模式：定義必須實現的步驟")
print()
print("簡單記憶：metaclass=ABCMeta = 建立「必須遵守規則」的父類！ 🎖️")