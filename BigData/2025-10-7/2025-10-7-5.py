import pandas as pd
df = pd.read_csv("BigData/2025-10-7/shoes.csv")
print(df)
size_mapping = {"XXL": 5,
                "XL": 4,
                "L": 3,
                "M": 2,
                "S": 1,
                "XS": 0}
df["Size"] = df["Size"].map(size_mapping)   #用map()將Size欄位的文字轉為數字
print("---------------------------------------------------")
print(df)
