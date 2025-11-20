import pandas as pd
import numpy as np
usecol_func = lambda x: 'UGDS_' in x or x == 'INSTNM'
college = pd.read_csv('BigData/2025-10-7/college.csv',
                      index_col='INSTNM',   #設定instnm為索引
                      usecols=usecol_func) #只讀取欄位名稱包含UGDS_的欄位及INSTNM欄位
print(college)
college_stacked = college.stack()
print(college_stacked)       # 此步驟為轉長格式，NaN 被移除是因為 stack(dropna=True) 的預設行為
college_stacked_unstacked = college_stacked.unstack()     # 此步驟為還原，將資料從長格式轉回寬格式
print(college_stacked_unstacked)