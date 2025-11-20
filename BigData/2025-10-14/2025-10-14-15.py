import matplotlib.pyplot as plt
plt.rcParams['font.sans-serif'] ='Microsoft JhengHei'
plt.rcParams['font.size']=12
x = [26,12,21,25,35]
labels = '高雄','花蓮','台中','澎湖','宜蘭'
explode = (0.2, 0, 0, 0,0) # 只突出顯示第一塊
plt.pie(
    x,                    # 数值数据
    labels=labels,        # 地区标签
    explode=explode,      # 突出显示设置
    autopct='%.1f%%',     # 显示百分比（保留1位小数）
    shadow=True           # 添加阴影效果
)
plt.show()
