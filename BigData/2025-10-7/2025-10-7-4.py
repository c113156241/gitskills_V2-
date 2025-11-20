import pandas as pd
df = pd.read_csv("BigData/2025-10-7/sales.csv")
df1 = df.drop_duplicates("Country")   #刪除Country欄位的重複值,保留第一個
print(df1)