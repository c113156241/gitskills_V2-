# Restaurant 類別
class Restaurant:
    def __init__(self, RestaurantName, CuisineType):
        self.RestaurantName = RestaurantName
        self.CuisineType = CuisineType
    
    def DescribeRestaurant(self):
        print(f"餐廳名稱：{self.RestaurantName}")
        print(f"料理類型：{self.CuisineType}")
    
    def OpenRestaurant(self):
        print(f"{self.RestaurantName} 正在營業中")


# 主程式
restaurant = Restaurant("美味餐廳", "義式料理")
restaurant.DescribeRestaurant()
restaurant.OpenRestaurant()
