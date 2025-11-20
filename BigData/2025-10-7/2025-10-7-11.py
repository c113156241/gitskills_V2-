import pandas as pd
import numpy as np
crime = pd.read_hdf('BigData/2025-10-7/crime.h5', key='crime')
types = crime.dtypes
print(types)             # 顯示各欄位的資料型別
mem_cat = crime.memory_usage().sum()      # 計算記憶體使用量（位元組）
#計算轉換後的記憶體使用量
mem_obj = (crime.astype({'OFFENSE_TYPE_ID':'object','OFFENSE_CATEGORY_ID':'object','NEIGHBORHOOD_ID':'object'}).memory_usage(deep=True).sum())              
crime = crime.set_index('REPORTED_DATE') # 設定索引
print(crime)