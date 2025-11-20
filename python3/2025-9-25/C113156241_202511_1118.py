#---------------------------------------------------------------------------------------------------
#一.

class MenuItem:
    def GetName(self):
        return self.name
    def GetPrice(self):
        return self.price
class BigMacCombo(MenuItem):
    def __init__(self):
        self.name='Big Mac Combo'
        self.price=129.0

class AddonDecorator(MenuItem):
    def __init__(self,item:MenuItem):
        self.item=item
    def GetName(self):
        return self.item.GetName()
    def GetPrice(self):
        return self.item.GetPrice()
class NuggetsDecorator(AddonDecorator):
    def __init__(self,item:MenuItem,pieces:int=6):
        super().__init__(item)
        self.pieces=pieces
        self.delta = 49.0 if pieces<=6 else 79.0
    def GetName(self):
        return f"{self.item.GetName()}+Nuggets({self.pieces})"
    def GetPrice(self):
        return self.item.GetPrice()+self.delta
class FriesUpsizeDecorator(AddonDecorator):
    def __init__(self,item:MenuItem):
        super().__init__(item)
        self.delta = 20.0
    def GetName(self):
        return self.item.GetName()+"Fries Upsize"
    def GetPrice(self):
        return self.item.GetPrice()+self.delta 
if __name__=="__main__":
    order_a=NuggetsDecorator(BigMacCombo(),pieces=6)
    print(order_a.GetName(),order_a.GetPrice())
    order_b=FriesUpsizeDecorator(BigMacCombo())
    print(order_b.GetName(),order_b.GetPrice())
    #答案B.
    order_C=FriesUpsizeDecorator(NuggetsDecorator(BigMacCombo(),pieces=10))
    print(order_C.GetName(),order_C.GetPrice())

#問題A. 這是裝飾者模式，主要目的為在不改變原有方法的情況達到加購的效果
    
print("-"*50)

#----------------------------------------------------------------------------
#二.
class Car:
    def Spec(self):
        raise NotImplementedError
    
    def RangeKm(self) -> int:
        raise NotImplementedError
class Truck:
    def Spec(self):
        raise NotImplementedError
    
    def PayloadKg(self) -> int:
        raise NotImplementedError
# 抽象工廠
class VehicleFactory:
    def CreateCar(self) -> Car:
        raise NotImplementedError
    
    def CreateTruck(self) -> Truck:
        raise NotImplementedError
# ICE產品
class ICECar(Car):
    def Spec(self):
        print("ICE 汽車規格：內燃機引擎")
    
    def RangeKm(self) -> int:
        return 500
class ICETruck(Truck):
    def Spec(self):
        print("ICE 卡車規格：內燃機引擎")
    
    def PayloadKg(self) -> int:
        return 5000
# EV產品
class EVCar(Car):
    def Spec(self):
        print("EV 汽車規格：純電動引擎")
    
    def RangeKm(self) -> int:
        return 400
class EVTruck(Truck):
    def Spec(self):
        print("EV 卡車規格：純電動引擎")
    
    def PayloadKg(self) -> int:
        return 3000
# ICE  工廠
class IceFactory(VehicleFactory):
    def CreateCar(self) -> Car:
        return ICECar()
    
    def CreateTruck(self) -> Truck:
        return ICETruck()
# EV 工廠
class EvFactory(VehicleFactory):
    def CreateCar(self) -> Car:
        return EVCar()
    
    def CreateTruck(self) -> Truck:
        return EVTruck()

def GetFactory(kind: str) -> VehicleFactory:
    kind = kind.lower()
    if kind == "ice":
        return IceFactory()
    if kind == "ev":
        return EvFactory()
    
    raise ValueError("Unknown factory kind")


# 主程式
if __name__ == "__main__":
    kind = input("選擇產品線(ice / ev):")
    factory = GetFactory(kind)
    car = factory.CreateCar()
    truck = factory.CreateTruck()
    
    car.Spec()
    print("續航(km):", car.RangeKm())
    
    truck.Spec()
    print("載重(kg):", truck.PayloadKg())




print("-"*50)
#------------------------------------------------------------------------------
#三.

class SporTeam:
    def __init__(self,TeamName,SportType):
        self.TeamName=TeamName
        self.SportType=SportType
    def DescribeTeam(self):
        print(f"{self.TeamName}為美國職業{self.SportType}隊")
    def StartGane(self):
        print(f"{self.TeamName} 的比賽正在進行中!")
SporTeam1=SporTeam("湖人隊","籃球")
SporTeam1.DescribeTeam()
SporTeam1.StartGane()


