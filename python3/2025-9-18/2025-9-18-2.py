import math
class Circle:  # 定義類別
    def __init__(self, radius:int = 15):  # 把物件初始化
        self.radius = radius
    def CalcPerimeter(self) -> float: # 定義方法計算圓周長
        return 2 * self.radius * math.pi
    def RoundArea(self)-> float:  # 定義方法計算圓面積
        return self.radius * self.radius * math.pi
if __name__ == '__main__': 
    # 產生物件
    r1 = Circle(12)
    print('圓的半徑:', r1.radius)
    periphery = r1.CalcPerimeter()
    print('圓周長:', periphery)
    area = r1.RoundArea()
    print('圓面積:', area)

