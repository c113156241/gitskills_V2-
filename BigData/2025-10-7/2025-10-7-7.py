import pandas as pd
import numpy as np
state_fruit2 = pd.read_csv('BigData/2025-10-7/state_fruit2.csv')
print(state_fruit2)
stacked_data3 = state_fruit2.melt()
print(stacked_data3)
state_fruit4 = state_fruit2.melt(id_vars=['State'], value_vars=['Apple', 'Orange', 'Banana'])
print(state_fruit4)       #id_vars：指定不參與轉換的欄位   #value_vars：指定需要壓疊的欄位