import pandas as pd

data = {'種類': ["Bike","Bus","Car","Truck"],
'數量': [3,4,6,2],
'輪數': [2,4,4,6] }   
df = pd.DataFrame(data) #建立DataFrame  
df.set_index("種類", inplace=True)
df2 = df.drop(["Bus", "Truck"])      #去除Bus與Truck這幾列
print(df2)


 
df = pd.DataFrame(data) 
df.set_index("種類", inplace=False)
df3 = df.drop(df.index[[0, 2]])    #去除第0與第2列
print(df3)



df = pd.DataFrame(data) 
df.set_index("種類", inplace=True)
df4 = df.drop(["輪數"], axis=1)     #去除"輪數"中這個欄位
print(df4)
