def Entirely():        # 購物金額
    return 455.0
def Discount(price):   # 滿500元打9折，否則原價
    if price() >= 500.0:
        return lambda: price() * 0.9
    else:
        return lambda: price()
if __name__ == '__main__':
    Entirely = Discount(Entirely)   # 呼叫函式
    print('合計：', Entirely())