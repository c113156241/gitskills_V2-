import yfinance as yf
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# 設定中文顯示
plt.rcParams['font.sans-serif'] = ['Microsoft JhengHei']
plt.rcParams['axes.unicode_minus'] = False

# 定義投資標的
stocks = {
    '2330.TW': '台積電',
    '2317.TW': '鴻海',
    '2454.TW': '聯發科',
    '2882.TW': '國泰金',
    '2891.TW': '中信金',
    '0050.TW': '元大台灣50',
    'AAPL': '蘋果',
    'NVDA': '輝達',
    'MSFT': '微軟',
    'GOOGL': '谷歌'
}

print("="*70)
print("投資組合分析系統")
print("="*70)

# 下載股價資料
print("\n正在下載股價資料...")
price_list = []
for ticker, name in stocks.items():
    try:
        df = yf.download(ticker, start="2022-01-01", end="2025-11-24", progress=False)
        if not df.empty:
            temp = df[['Close']].copy()
            temp.columns = [name]
            price_list.append(temp)
            print(f"✓ {name} ({ticker}) 下載完成")
    except Exception as e:
        print(f"✗ {name} ({ticker}) 下載失敗: {e}")

# 合併資料
prices = pd.concat(price_list, axis=1).dropna()

# 計算日報酬率
returns = prices.pct_change().dropna()

print("\n" + "="*70)
print("步驟1：計算各標的統計特性")
print("="*70)

# 計算年化報酬率和波動度
annual_returns = returns.mean() * 252
annual_volatility = returns.std() * np.sqrt(252)

# 建立摘要表
summary = pd.DataFrame({
    '年化報酬率': annual_returns * 100,
    '年化波動度': annual_volatility * 100,
    '夏普比率': annual_returns / annual_volatility
}).sort_values('夏普比率', ascending=False)

print(summary.round(2))

print("\n" + "="*70)
print("步驟2：計算相關係數矩陣")
print("="*70)

correlation = returns.corr()
print(correlation.round(3))

print("\n" + "="*70)
print("步驟3：生成隨機投資組合 (蒙地卡羅模擬)")
print("="*70)

# 蒙地卡羅模擬：生成 10000 個隨機投資組合
num_portfolios = 10000
results = np.zeros((4, num_portfolios))

np.random.seed(42)

for i in range(num_portfolios):
    # 隨機生成權重
    weights = np.random.random(len(stocks))
    weights = weights / np.sum(weights)  # 標準化為總和 1
    
    # 計算投資組合報酬率
    portfolio_return = np.sum(weights * annual_returns)
    
    # 計算投資組合波動度
    portfolio_volatility = np.sqrt(
        np.dot(weights.T, np.dot(returns.cov() * 252, weights))
    )
    
    # 計算夏普比率（假設無風險利率為 0）
    sharpe_ratio = portfolio_return / portfolio_volatility
    
    # 儲存結果
    results[0, i] = portfolio_return
    results[1, i] = portfolio_volatility
    results[2, i] = sharpe_ratio
    results[3, i] = i

# 找出最佳投資組合
max_sharpe_idx = np.argmax(results[2])
min_vol_idx = np.argmin(results[1])

print(f"\n已生成 {num_portfolios:,} 個投資組合")

print("\n" + "="*70)
print("步驟4：最佳投資組合推薦")
print("="*70)

# 重新計算最佳投資組合的權重
np.random.seed(42)
for i in range(int(results[3, max_sharpe_idx]) + 1):
    weights = np.random.random(len(stocks))
    weights = weights / np.sum(weights)

print("\n【推薦方案1】最高夏普比率投資組合")
print("-" * 70)
print(f"預期年化報酬率: {results[0, max_sharpe_idx]*100:.2f}%")
print(f"預期年化波動度: {results[1, max_sharpe_idx]*100:.2f}%")
print(f"夏普比率: {results[2, max_sharpe_idx]:.3f}")
print("\n資產配置:")
portfolio_df = pd.DataFrame({
    '標的': list(stocks.values()),
    '權重': weights * 100
}).sort_values('權重', ascending=False)
for idx, row in portfolio_df.iterrows():
    if row['權重'] >= 5:  # 只顯示權重 >= 5% 的
        print(f"  {row['標的']:10s} {row['權重']:6.2f}%")

# 計算最小波動度投資組合
np.random.seed(42)
for i in range(int(results[3, min_vol_idx]) + 1):
    weights_min_vol = np.random.random(len(stocks))
    weights_min_vol = weights_min_vol / np.sum(weights_min_vol)

print("\n【推薦方案2】最低風險投資組合")
print("-" * 70)
print(f"預期年化報酬率: {results[0, min_vol_idx]*100:.2f}%")
print(f"預期年化波動度: {results[1, min_vol_idx]*100:.2f}%")
print(f"夏普比率: {results[2, min_vol_idx]:.3f}")
print("\n資產配置:")
portfolio_df_min = pd.DataFrame({
    '標的': list(stocks.values()),
    '權重': weights_min_vol * 100
}).sort_values('權重', ascending=False)
for idx, row in portfolio_df_min.iterrows():
    if row['權重'] >= 5:
        print(f"  {row['標的']:10s} {row['權重']:6.2f}%")

print("\n" + "="*70)
print("步驟5：視覺化效率前緣")
print("="*70)

# 繪製效率前緣
plt.figure(figsize=(12, 8))

# 散點圖：所有投資組合
scatter = plt.scatter(results[1, :] * 100, results[0, :] * 100,
                     c=results[2, :], cmap='viridis',
                     marker='o', s=10, alpha=0.3)

# 標記最佳投資組合
plt.scatter(results[1, max_sharpe_idx] * 100, results[0, max_sharpe_idx] * 100,
           marker='*', color='red', s=500, label='最高夏普比率')
plt.scatter(results[1, min_vol_idx] * 100, results[0, min_vol_idx] * 100,
           marker='*', color='blue', s=500, label='最低波動度')

# 標記個別股票
for i, name in enumerate(stocks.values()):
    plt.scatter(annual_volatility[i] * 100, annual_returns[i] * 100,
               marker='o', s=100, color='orange', edgecolors='black', linewidth=2)
    plt.annotate(name, (annual_volatility[i] * 100, annual_returns[i] * 100),
                xytext=(5, 5), textcoords='offset points', fontsize=8)

plt.colorbar(scatter, label='夏普比率')
plt.xlabel('年化波動度 (%)', fontsize=12)
plt.ylabel('年化報酬率 (%)', fontsize=12)
plt.title('投資組合效率前緣', fontsize=16, fontweight='bold')
plt.legend()
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.show()

print("\n✓ 圖表已顯示")
print("="*70)
print("分析完成！")
print("="*70)
