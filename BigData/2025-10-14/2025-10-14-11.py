import matplotlib.pyplot as plt

# 設定中文字體
plt.rcParams['font.sans-serif'] = 'Microsoft JhengHei'
plt.rcParams['axes.unicode_minus'] = False

# 月份數據
months = ['一月', '二月', '三月', '四月', '五月', '六月', '七月', '八月', '九月', '十月', '十一月', '十二月']
# 兼職工作收入數據，假設這是你的實際收入數據
income_data = [1000, 1200, 1400, 1100, 1300, 1500, 1600, 1800, 1900, 1700, 2000, 2200]
# 創建折線圖
plt.plot(months, income_data, marker='o', linestyle='-', color='b')
# 添加標題和標籤
plt.title('各月份兼職工作收入資料')
plt.xlabel('月份')
plt.ylabel('收入 (美元)')
# 旋轉 x 軸標籤以避免重疊
plt.xticks(rotation=45)
# 顯示圖表
plt.tight_layout()
plt.grid(True)  # 添加網格線
plt.show()
