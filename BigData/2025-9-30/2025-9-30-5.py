import pandas as pd
data = {'種類': ["Bike","Bus","Car","Truck"],
'數量': [3,4,6,2],
'輪數': ["2","4","4","6"] } 
df = pd.DataFrame(data, index=["A","B","C","D"]) 
print(df["種類"])
print(df[["數量", "輪數"]].head(3))   #從資料中選取的資料中取前3筆記錄
df.to_csv("BigData/2025-9-30/vehicles.csv",index=False,encoding="big5")
df.to_json("BigData/2025-9-30/vehicles.json",force_ascii=False,indent=4)