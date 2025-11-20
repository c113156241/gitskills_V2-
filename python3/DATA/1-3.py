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


# ===在此處實作具體產品與具體工廠===

# ICE（內燃機）產品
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


# EV（電動車）產品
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


# ICE 工廠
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
    kind = input("選擇產品線（ice / ev）：")
    factory = GetFactory(kind)
    car = factory.CreateCar()
    truck = factory.CreateTruck()
    
    car.Spec()
    print("續航(km)：", car.RangeKm())
    
    truck.Spec()
    print("載重(kg)：", truck.PayloadKg())
