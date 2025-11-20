class RemoveAt():
    def __init__(self, x = 0, y = 0):
        self.x = x
        self.y = y

print("=== 記憶體位址示範 ===")

# 創建多個物件，觀察不同的記憶體位址
obj1 = RemoveAt(10, 20)
obj2 = RemoveAt(30, 40)
obj3 = RemoveAt(50, 60)

print(f'obj1的記憶體位址: {id(obj1)}')
print(f'obj2的記憶體位址: {id(obj2)}')
print(f'obj3的記憶體位址: {id(obj3)}')

print("\n=== 參照複製示範 ===")
obj4 = obj1  # 複製參照，不創建新物件
print(f'obj1的記憶體位址: {id(obj1)}')
print(f'obj4的記憶體位址: {id(obj4)}')
print(f'兩者是否相同: {id(obj1) == id(obj4)}')

print("\n=== 記憶體位址的組成 ===")
addr = id(obj1)
print(f'十進制位址: {addr}')
print(f'十六進制位址: {hex(addr)}')
print(f'二進制位址: {bin(addr)}')