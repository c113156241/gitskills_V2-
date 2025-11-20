import matplotlib.pyplot as plt
plt.rcParams['font.sans-serif'] ='Microsoft JhengHei'
plt.rcParams['axes.unicode_minus'] = False
plt.rcParams['font.size']=12
labels = ['北區', '中區', '南區', '東區', '離島']
colors = ['#4daf4a', '#377eb8', '#ff7f00', '#984ea3', '#e41a1c']
x = [1, 2, 3, 4, 5]
plt.pie(
x,
labels=labels,  # 圖外的地區標籤
colors=colors,  # 自訂顏色
startangle=90,  # 起始角度
shadow=True,  # 陰影效果
autopct='%.1f%%',  # 顯示百分比，保留一位小數
textprops={'color':'black','weight':'bold','size':12},  # 調整文字顏色、粗細與大小
wedgeprops={'linewidth':2,'edgecolor':'white','width':0.6} # 調整楔形邊框寬度、顏色與內半徑
)
plt.title('各地區營業額比例')
plt.show()
