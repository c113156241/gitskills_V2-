import matplotlib.pyplot as plt
explode = [0.2, 0, 0, 0,0]
fig ,ax = plt.subplots(figsize=(12,8)) # 設定圖表大小 figsize=(寬,高) ax:子圖 fig:圖表
Happiness_index_Male = [60, 40, 70, 65, 85]  # 男性幸福指數
#Happiness_index_Female = [30, 60, 70, 55, 75]
import pandas as pd
city = ['Delhi', 'Beijing', 'Washington', 'Tokyo', 'Moscow']
ax.pie(Happiness_index_Male,
labels=city,     # 圖外的city標籤
autopct='%.1f%%', # 比例格式
     explode=explode,  # 凸顯
     shadow = True), # 陰影
ax.set_title("Happiness index of five countries",fontsize=20)
ax.legend(city, loc=3, fontsize='small') # 圖例說明 loc:位置
plt.show()
