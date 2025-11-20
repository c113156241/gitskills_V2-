
import pandas as pd
df = pd.read_csv("BigData/2025-10-7/titanic_test.csv")
print(df["Age"].isnull().sum())  #計算Age欄位的空值(null或NaN)數量
df["Age"] = df["Age"].fillna(value=20)  #填補Age欄位的空值為20
print(df["Age"].isnull().sum())  #計算填補後的Age欄位的空值(null或NaN)數量

print("---------------------------------------------------")
df = pd.read_csv("BigData/2025-10-7/titanic_test.csv")   
df["Age"] = df["Age"].fillna(df["Age"].mean())   #用平均值填補Age欄位的空值
print(df["Age"].isnull().sum())







