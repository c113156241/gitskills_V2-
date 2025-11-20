import pandas as pd
data2 = {
    "row1": {"種類": "Bike", "數量": 3, "輪數": 2},
    "row2": {"種類": "Bus", "數量": 4, "輪數": 4}
}
df3 = pd.DataFrame.from_dict(data2, orient="index")
print(df3)