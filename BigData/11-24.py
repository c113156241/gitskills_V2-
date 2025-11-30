import pandas as pd
import numpy as np
import yfinance as yf
import matplotlib.pyplot as plt
import statsmodels.api as sm
NVDAdf=yf.download("NVDA", start="2020-01-01", end="2023-01-01")
df2882=yf.download("2882.TW", start="2020-01-01", end="2023-01-01")
df2330=yf.download("2330.TW", start="2020-01-01", end="2023-01-01")
df2303=yf.download("2303.TW", start="2020-01-01", end="2023-01-01")
NVDAClose=NVDAdf['Close']
df2882Close=df2882['Close']
df2330Close=df2330['Close']
df2303Close=df2303['Close']
close = pd.merge(NVDAClose, df2882Close, 
on='Date').merge(df2330Close, on='Date').merge(df2303Close, 
on='Date')
#print(close.head())
simple_NVDA= (NVDAClose-NVDAClose.shift(1))/NVDAClose.shift(1)
simple_2882= (df2882Close-df2882Close.shift(1))/df2882Close.shift(1)
simple_2330= (df2330Close-df2330Close.shift(1))/df2330Close.shift(1)
simple_2303= (df2303Close-df2303Close.shift(1))/df2303Close.shift(1)
simple_return = pd.merge(simple_NVDA, simple_2882, 
on='Date').merge(simple_2330, on='Date').merge(simple_2303, on='Date')
simple_return.columns=['NVDA','2882.TW','2330.TW','2303.TW']
simple_return=simple_return.dropna()

# 相關係數矩陣
correlation=simple_return.corr()
print("相關係數矩陣:")
print(correlation)
print("\n" + "="*60 + "\n")

# OLS 回歸分析：以 NVDA 為應變數 (y)，台股三檔為自變數 (X)
y = simple_return['NVDA']
X = simple_return[['2882.TW', '2330.TW', '2303.TW']]
X = sm.add_constant(X)  # 加入截距項

# 建立 OLS 模型
model = sm.OLS(y, X)
results = model.fit()

# 顯示回歸結果
print("OLS 回歸模型摘要:")
print("應變數 (Y): NVDA 報酬率")
print("自變數 (X): 2882國泰金, 2330台積電, 2303聯電 報酬率")
print("="*60)
print(results.summary())



