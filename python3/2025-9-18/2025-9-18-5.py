def Discount(price):   # 定義裝飾器函式
    if price() >= 500.0:
        return lambda: price() * 0.9
    else:
        return lambda: price()
@Discount          # 裝飾器
def Entirely():    # 購物金額
    return 455.0
if __name__ == '__main__':
    print('合計：', Entirely())