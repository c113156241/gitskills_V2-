from abc import ABC, abstractmethod
# ========== 產品層==========
class Burger:  # 漢堡
    name: str = ""
    price: float = 0.0
    type: str = "BURGER"
    def GetPrice(self) -> float:
        return self.price
    def SetPrice(self, price: float) -> None:
        self.price = price
    def GetName(self) -> str:
        return self.name
class CheeseBurger(Burger):
    def __init__(self):
        self.name = "cheese burger"
        self.price = 10.0
class SpicyChickenBurger(Burger):
    def __init__(self):
        self.name = "spicy chicken burger"
        self.price = 15.0
class Snack:    # 小吃
    name: str = ""
    price: float = 0.0
    type: str = "SNACK"
    def GetPrice(self) -> float:
        return self.price
    def SetPrice(self, price: float) -> None:
        self.price = price
    def GetName(self) -> str:
        return self.name
class Chips(Snack):
    def __init__(self):
        self.name = "chips"
        self.price = 6.0
class ChickenWings(Snack):
    def __init__(self):
        self.name = "chicken wings"
        self.price = 12.0
class Beverage:    # 飲料
    name: str = ""
    price: float = 0.0
    type: str = "BEVERAGE"
    def GetPrice(self) -> float:
        return self.price
    def SetPrice(self, price: float) -> None:
        self.price = price
    def GetName(self) -> str:
        return self.name
class Coke(Beverage):
    def __init__(self):
        self.name = "coke"
        self.price = 4.0
class Milk(Beverage):
    def __init__(self):
        self.name = "milk"
        self.price = 5.0
# ========== 以下為抽象工廠===========以上為產品層(列舉所有產品)==========================================================================
class MealFactory(ABC):
    @abstractmethod
    def create_burger(self) -> Burger:
        pass
    @abstractmethod
    def create_snack(self) -> Snack:
        pass
    @abstractmethod
    def create_beverage(self) -> Beverage:
        pass
# ========== 具體工廠（產品族）=============================================================================
class KidsMealFactory(MealFactory):       
    """兒童餐：起司漢堡+ 薯片+ 牛奶"""
    def create_burger(self) -> Burger:
        return CheeseBurger()
    def create_snack(self) -> Snack:
        return Chips()
    def create_beverage(self) -> Beverage:
        return Milk()
class SpicyMealFactory(MealFactory):
    """勁辣餐：勁辣雞堡+ 雞翅+ 可樂"""
    def create_burger(self) -> Burger:
        return SpicyChickenBurger()
    def create_snack(self) -> Snack:
        return ChickenWings()
    def create_beverage(self) -> Beverage:
        return Coke()
# ========== 客戶端========================================================================================
def show_meal(factory: MealFactory) -> float:
    burger = factory.create_burger()
    snack = factory.create_snack()
    drink = factory.create_beverage()
    total = burger.GetPrice() + snack.GetPrice() + drink.GetPrice()
    print(
    f"套餐內容：{burger.GetName()} (${burger.GetPrice():.1f}), "
    f"{snack.GetName()} (${snack.GetPrice():.1f}), "
    f"{drink.GetName()} (${drink.GetPrice():.1f})  → 合計${total:.1f}"
    )
    return total
if __name__ == "__main__":
    print("=== 兒童套餐===")
    show_meal(KidsMealFactory())
    print("\n=== 勁辣套餐===")
    show_meal(SpicyMealFactory())