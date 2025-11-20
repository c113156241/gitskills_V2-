class Motor():   # 父類別
    def __init__(self, name, price):
        self.name = name
        self.price = price
    def Equip(self):
        return self.price
    def Show(self): 
        return self.name
class sportCar(Motor):   # 子類別1
    def Equip(self):
        return self.price * 1.15 
class Hybrid(Motor):     # 子類別2
    def Equip(self):
        return self.price *1.2
if __name__ == '__main__':
    altiz = Motor('Altiz', 487500)   # 父類別物件
    print(f'{altiz.Show():8s} 定價{altiz.Equip():10,}')
    inno = sportCar('Innovate', 638000)   # 子類別物件
    print(f'{inno.Show():8s} 定價{inno.Equip():12,}')
    suv = Hybrid('SUV', 1150000)   # 子類別物件
    print(f'{suv.Show():8s} 定價{suv.Equip():12,}')