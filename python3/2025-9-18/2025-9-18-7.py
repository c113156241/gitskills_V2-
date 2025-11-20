def OuterNums(func):   # 定義函式為裝飾器
    def Inner(x, y):    # 接收參數
        x, y = eval(input('Two numbers:'))
        return func(x, y)
    return Inner
@OuterNums   # 裝飾器
def PlusNumbers(x, y):
    return x**2 + y**2
@OuterNums
def MinusNumbers(x, y):
    return x**2 - y**2
if __name__ == '__main__':
    a, b = 0, 0
    print('平方和:', PlusNumbers(a, b))
    print('平方差:', MinusNumbers(a, b))