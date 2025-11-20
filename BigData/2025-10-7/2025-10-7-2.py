import pandas as pd
df = pd.read_csv("BigData/2025-10-7/titanic_test.csv")
print(df["Age"].isnull().sum())  # 計算Age欄位的空值(null或NaN)數量
df2 = df.dropna(subset=["Age"])    # 刪除Age欄位中有空值的行      dropna()會刪除任何欄位有空值的列,subset指定只關心Age欄位
print(len(df2))   # 計算刪除空值後的資料筆數