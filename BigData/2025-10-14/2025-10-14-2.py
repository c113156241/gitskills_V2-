import matplotlib.pyplot as plt
plt.rcParams['font.sans-serif'] ='Microsoft JhengHei'
semesters = ['第一學期', '第二學期', '第三學期', '第四學期',
             '第五學期', '第六學期', '第七學期', '第八學期']
average_scores = [85, 88, 90, 87, 89, 91, 92, 93]  # 更換為你的實際數據
# 創建一個直條圖
plt.bar(semesters, average_scores, color='skyblue')   # 長條圖 
# 添加標題和標籤
plt.title('大學四年各學期平均分數')
plt.xlabel('學期')
plt.ylabel('平均分數')
# 顯示圖表
plt.xticks(rotation=45)  # 旋轉 x 軸標籤以避免重疊
plt.tight_layout()  # 自動調整圖表佈局，以確保標籤和圖形不重疊
plt.show()
