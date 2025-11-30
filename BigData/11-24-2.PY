import yfinance as yf
import pandas as pd
import numpy as np
import statsmodels.api as sm
df_2330=yf.download("2330.TW", start="2020-01-01", end="2025-11-24")
df_tsmc=yf.download("TSM", start="2020-01-01", end="2025-11-24")
close_2330=df_2330['Close']
close_tsmc=df_tsmc['Close']
simple_2330= (close_2330-close_2330.shift(1))/close_2330.shift(1)
simple_tsmc= (close_tsmc-close_tsmc.shift(1))/close_tsmc.shift(1)
simple_return = pd.concat([simple_2330, simple_tsmc], axis=1).astype(float)
simple_return.columns=['2330.TW','TSM']
simple_return=simple_return.dropna()

# 相關係數
corr_tsm=simple_return.corr()
print(corr_tsm)
model=sm.OLS(simple_return['2330.TW'], sm.add_constant(simple_return['TSM']))
results=model.fit()
print(results.summary())