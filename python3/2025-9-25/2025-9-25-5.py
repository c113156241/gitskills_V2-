class Beverage:
    name = ""
    price = 0.0
    type = "BEVERAGE"
    def GetPrice(self):
        print(self.price)
        return self.price
    def SetPrice(self, price):
        self.price = price
    def GetName(self):
        return self.name
# 具體飲料
class Coke(Beverage):
    def __init__(self):
        self.name = "Coke"
        self.price = 4.0
        
class Milk(Beverage):
    def __init__(self):
        self.name = "Milk"
        self.price = 5.0
        

# 抽象裝飾者
class DrinkDecorator(Beverage):
    def __init__(self, beverage: Beverage):   
        self.beverage = beverage
    def GetName(self):
        return self.beverage.GetName()
    def GetPrice(self):
        return self.beverage.GetPrice()
# 具體裝飾者：加冰
class IceDecorator(DrinkDecorator):
    def GetName(self):
        return self.beverage.GetName() + " + Ice"
    def GetPrice(self):
        print("0.3")
        return self.beverage.GetPrice() + 0.3
# 具體裝飾者：加糖
class SugarDecorator(DrinkDecorator):
    def GetName(self):
        return self.beverage.GetName() + " + Sugar"
    def GetPrice(self):
        print("0.5")
        return self.beverage.GetPrice() + 0.5     #例如 SugarDecorator(IceDecorator( Coke())) 則self.beverage=IceDecorator( Coke())
                                                   #因def __init__(self, beverage: Beverage): self.beverage = beverage
# 測試情境
if __name__ == "__main__":
    coke = Coke()
    print("原始飲料：", coke.GetName(), coke.GetPrice())
    ice_coke = IceDecorator(coke)
    print("裝飾後：", ice_coke.GetName(), ice_coke.GetPrice())
    sweet_milk = SugarDecorator(Milk())
    print("裝飾後：", sweet_milk.GetName(), sweet_milk.GetPrice())
    print(IceDecorator(coke).GetName(), IceDecorator(coke).GetPrice())  
    #多層裝飾
    sweet_ice_coke = SugarDecorator(IceDecorator( Coke()))   #ice_coke=IceDecorator(coke)
    print("多層裝飾後：", sweet_ice_coke.GetName(), sweet_ice_coke.GetPrice())   
    #SugarDecorator()->GetPrice()-->IceDecorator()-->GetPrice()-->Coke()-->GetPrice()