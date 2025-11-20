import pandas as pd
df1 = pd.read_csv("BigData/2025-9-30/vehicles.csv", encoding="big5")
df2 = pd.read_json("BigData/2025-9-30/vehicles.json")
print(df1)
print(df2)