# 基底類別 Restaurant
class Restaurant:
    def __init__(self, RestaurantName, CuisineType):
        self.RestaurantName = RestaurantName
        self.CuisineType = CuisineType
    
    def DescribeRestaurant(self):
        print(f"餐廳名稱：{self.RestaurantName}")
        print(f"料理類型：{self.CuisineType}")
    
    def OpenRestaurant(self):
        print(f"{self.RestaurantName} 正在營業中")


# 子類別 IceCreamStand
class IceCreamStand(Restaurant):
    def __init__(self, RestaurantName, CuisineType, flavors):
        super().__init__(RestaurantName, CuisineType) 
        self.flavors = flavors
    
    def DisplayFlavors(self):
        print("提供的冰淇淋口味：")
        for flavor in self.flavors:
            print(f"  - {flavor}")


# 主程式
ice_cream_shop = IceCreamStand("快樂冰淇淋店", "冰品甜點", ["香草", "巧克力", "草莓", "芒果"])
ice_cream_shop.DescribeRestaurant()
ice_cream_shop.DisplayFlavors()
