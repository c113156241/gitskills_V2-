import pandas as pd
df1 = pd.DataFrame({"Name":["A", "B"],"Value":[11, 12]})
df2 = pd.DataFrame({"Name":["C"],"Value":[23]})
df3 = pd.concat([df1, df2], ignore_index=True)   #用於將多個 DataFrame 進行 縱向（列）或橫向（欄）拼接--> df1,df2
print(df3)


df4 = pd.DataFrame({"Name":["A","B"],"Value":[11, 12]})
df5 = pd.DataFrame({"Size":["XL","L"]})
df6 = pd.concat([df4, df5], axis=1)  # axis=1 = 欄的維度（左右方向）
print(df6)                           # axis=0 = 列的維度（上下方向）
                           

df7= pd.DataFrame() 
df8= pd.DataFrame()
df7["character"] = ["Rachel Green", "Monica Geller", "Phoebe Buffay"] 
df7["cast"] = ["Jennifer Aniston", "Courteney Cox", "Lisa Kudrow"] 

df8["character"] = ["Joey Tribbiani", "Chandler Bing", "Ross Geller"] 
df8["cast"] = ["Matt LeBlanc", "Matthew Perry", "David Schwimmer"] 
df9 = pd.concat([df7, df8], ignore_index=True)
print(df9)
