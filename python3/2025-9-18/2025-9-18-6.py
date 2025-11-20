def number1(x, y):
    return x**2 + y**2

def number2(x, y):
    return x**2 - y**2

a,b = eval(input("請輸入兩個數字:"))
print("number1 =", number1(a,b))
print("number2 =", number2(a,b))