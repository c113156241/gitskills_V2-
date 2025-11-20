import pandas as pd
import numpy as np
pd.set_option('display.max_columns', 4, 'display.max_rows', 10, 'display.max_colwidth', 12) # 設定顯示選項 其中分別為欄位數、列數、欄位內容長度
state_fruit = pd.read_csv('BigData/2025-10-7/state_fruit.csv', index_col=0)
print("原始資料:")
print(state_fruit)
print("堆疊後:")
stacked_data = state_fruit.stack()
print(stacked_data)
print("重設索引後:")
stacked_data = stacked_data.reset_index()
print(stacked_data)