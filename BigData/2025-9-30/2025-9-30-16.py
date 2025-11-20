import pandas as pd
data = {'種類': ["Bike","Bus","Car","Truck"],
'數量': [3,4,6,2],
'輪數': ["2","4","4","6"] } 
df = pd.DataFrame(data, index=["A","B","C","D"]) 
print(df)
print(df.loc["A", "數量"])  #輸出3
print(df.loc[["C","D"], ["數量","輪數"]]) #輸出C、D列的數量、輪數