class Beverage: 
    def SetPrice(self, price): 
        self.price = price 
    def GetName(self): 
        return self.name 
    def GetPrice(self): 
        return self.price 
class Coke(Beverage): 
    def __init__(self): 
        self.name = "Coke" 
        self.price = 4.0 
class Milk(Beverage): 
    def __init__(self): 
        self.name = "Milk" 
        self.price = 5.0 
class DrinkDecorator(Beverage): 
    def __init__(self, beverage): 
        self.beverage = beverage 
    def GetName(self): 
        return self.beverage.GetName() 
    def GetPrice(self): 
        return self.beverage.GetPrice() 
class IceDecorator(DrinkDecorator): 
    def GetName(self): 
        return self.beverage.GetName() + " + Ice" 
    def GetPrice(self): 
        return self.beverage.GetPrice() + 0.3 
class SugarDecorator(DrinkDecorator): 
    def GetName(self):
        return self.beverage.GetName() + " + Sugar" 
    def GetPrice(self): 
        return self.beverage.GetPrice() + 0.5 

# 測試情境 
if __name__ == "__main__": 
    print("基本測試：")
    coke = Coke() 
    print(coke.GetName(), coke.GetPrice()) 
    iceCoke = IceDecorator(coke) 
    print(iceCoke.GetName(), iceCoke.GetPrice()) 
    sweetMilk = SugarDecorator(Milk()) 
    print(sweetMilk.GetName(), sweetMilk.GetPrice())
    
    print("\n同時加冰與加糖：")
    # 方法2：一行式寫法
    drink = SugarDecorator(IceDecorator(Milk()))
    print(drink.GetName(), drink.GetPrice())

