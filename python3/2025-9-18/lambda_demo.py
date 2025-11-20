print("=== Lambda 函式詳解 ===\n")

# 1. 基本 Lambda 範例
print("1. 基本 Lambda 用法")
# 傳統函式寫法
def add_traditional(x, y):
    return x + y

# Lambda 寫法（匿名函式）
add_lambda = lambda x, y: x + y

print(f"傳統函式: add_traditional(3, 5) = {add_traditional(3, 5)}")
print(f"Lambda函式: add_lambda(3, 5) = {add_lambda(3, 5)}")

print("\n" + "="*50)

# 2. 在原程式中的 Lambda 用法
print("2. 原程式中的 Lambda 解析")

def get_price():
    return 455.0

def apply_discount(price_func):
    if price_func() >= 500.0:
        # 這個 lambda 會記住 price_func，當被呼叫時才執行 price_func() * 0.9
        return lambda: price_func() * 0.9
    else:
        # 這個 lambda 會記住 price_func，當被呼叫時才執行 price_func()
        return lambda: price_func()

# 示範過程
print("原始金額函式:", get_price())
discount_func = apply_discount(get_price)
print("Lambda函式類型:", type(discount_func))
print("Lambda執行結果:", discount_func())

print("\n" + "="*50)

# 3. Lambda vs 傳統函式比較
print("3. Lambda vs 傳統函式比較")

# 方法A：使用 Lambda（原程式的做法）
def discount_with_lambda(price_func):
    if price_func() >= 500.0:
        return lambda: price_func() * 0.9  # 匿名函式
    else:
        return lambda: price_func()

# 方法B：使用傳統函式
def discount_traditional(price_func):
    if price_func() >= 500.0:
        def apply_90_percent():  # 有名函式
            return price_func() * 0.9
        return apply_90_percent
    else:
        def no_discount():       # 有名函式
            return price_func()
        return no_discount

# 測試兩種方法
lambda_result = discount_with_lambda(get_price)
traditional_result = discount_traditional(get_price)

print(f"Lambda方法結果: {lambda_result()}")
print(f"傳統方法結果: {traditional_result()}")

print("\n" + "="*50)

# 4. Lambda 的其他常見用法
print("4. Lambda 的其他常見用法")

# 用於排序
students = [('Alice', 85), ('Bob', 90), ('Charlie', 78)]
students_sorted = sorted(students, key=lambda student: student[1])  # 按分數排序
print("學生分數排序:", students_sorted)

# 用於 map 函式
numbers = [1, 2, 3, 4, 5]
squares = list(map(lambda x: x**2, numbers))  # 計算平方
print("數字平方:", squares)

# 用於 filter 函式
even_numbers = list(filter(lambda x: x % 2 == 0, numbers))  # 篩選偶數
print("偶數篩選:", even_numbers)

print("\n" + "="*50)

# 5. 為什麼原程式要用 Lambda？
print("5. 原程式為什麼要用 Lambda？")
print("原因：需要返回一個'可呼叫的函式'，而不是直接返回計算結果")
print()

# 錯誤做法：直接返回結果
def wrong_discount(price_func):
    if price_func() >= 500.0:
        return price_func() * 0.9  # 直接返回數字
    else:
        return price_func()        # 直接返回數字

# 正確做法：返回函式
def correct_discount(price_func):
    if price_func() >= 500.0:
        return lambda: price_func() * 0.9  # 返回函式
    else:
        return lambda: price_func()        # 返回函式

print("錯誤做法返回:", type(wrong_discount(get_price)), "=", wrong_discount(get_price))
print("正確做法返回:", type(correct_discount(get_price)), "需要呼叫:", correct_discount(get_price)())