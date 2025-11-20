import datetime
date = datetime.date(year=2022, month=6, day=7)
time = datetime.time(hour=12, minute=30, second=19, microsecond=463198)
dt = datetime.datetime(year=2022, month=6, day=7, hour=12, minute=30, second=19,microsecond=463198)
print(f'date is {date}')
print(f'time is {time}')
print(f'datetime is {dt}')

print('----------------------------------------------------')
import pandas as pd
import numpy as np
timePd = pd.Timestamp(year=2021, month=12, day=21, hour=5,
             minute=10, second=8, microsecond=99)
print(timePd)
Timestamp=pd.Timestamp('2016/1/10')
print(Timestamp)
Timestamp=pd.Timestamp('Jan 3, 2019 20:45.56')
print(Timestamp)
tt=pd.to_datetime(100, unit='D', origin='2013-1-1') #100為數值，'D'表示時間單位'天'，'2013-1-1'表示起始日期，意思是從2013年1月1日開始的第100天
print(tt)
s = pd.Series([10, 100, 1000, 10000])  #預設初始日期為1970-01-01 Series 是一個帶有標籤（索引）的一維陣列
s=pd.to_datetime(s, unit='D')   #將數值轉換為日期  依序轉換為1970-01-01之後的第10天、第100天、第1000天、第10000天
print(s)