import math
def CalcPerimeter(radius):   # 算出圓周長
    return 2 * radius * math.pi
def RoundArea(radius):       # 算出圓面積
    return radius * radius * math.pi
if __name__ == '__main__':
    print(f'圓周長：{CalcPerimeter(15):4f}')
    print(f'圓面積：{RoundArea(15):4f}')

