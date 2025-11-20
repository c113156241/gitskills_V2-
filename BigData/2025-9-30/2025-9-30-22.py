import pandas as pd 
df1= pd.DataFrame() 
df2= pd.DataFrame()
df1["title"] = ["The Avengers", "Avengers: Age of Ultron", "Avengers: Infinity War", "Avengers: Endgame"]
df1["release_year"] = [2012, 2015, 2018, 2019]
df2["title"] = ["Avengers: Infinity War", "Avengers: Endgame", "The Avengers", "Avengers: Age of Ultron"]
df2["rating"] = [8.5, 8.6, 8.5, 7.3]
df3 = pd.merge(df1, df2)    #欄位依df1排序為準
print(df3)


print("----------------------------------------")

data1 = {'Name':['Jai', 'Princi', 'Gaurav', 'Anuj'],
'Age':[27, 24, 22, 32]}
data2 = {'Address':['Allahabad', 'Kannuaj', 'Allahabad', 'Kannuaj'],
'Qualification':['MCA', 'Phd', 'Bcom', 'B.hons']}
df = pd.DataFrame(data1,index=['K0', 'K1', 'K2', 'K3'])
df1 = pd.DataFrame(data2, index=['K0', 'K2', 'K3', 'K4'])
print(df, "\n\n", df1)
res = df.join(df1)
res1 = df.join(df1, how='outer')   #外連接 保留所有索引
print(res)
print(res1)
