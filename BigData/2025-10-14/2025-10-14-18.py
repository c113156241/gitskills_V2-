import numpy
import matplotlib.pyplot as plt
plt.rcParams['font.sans-serif'] ='Microsoft JhengHei'
plt.rcParams['axes.unicode_minus'] = False
plt.rcParams['font.size']=12
group1_x = numpy.random.normal(10, 10, 100) # group1_x: 平均值10，標準差10，數量100
group1_y = numpy.random.normal(10, 10, 100) # group1_y: 平均值10，標準差10，數量100
group2_x = numpy.random.normal(50, 10, 100) # group2_x: 平均值50，標準差10，數量100
group2_y = numpy.random.normal(50, 10, 100) # group2_y: 平均值50，標準差10，數量100
plt.scatter(group1_x, group1_y, color='blue', label='Group A', alpha=0.6) #scatter:散點圖 label:圖例說明 alpha:透明度
plt.scatter(group2_x, group2_y, color='red', label='Group B', alpha=0.6) #scatter:散點圖 label:圖例說明 alpha:透明度
plt.legend() #顯示圖例
plt.title('分類散點圖')
plt.xlabel('X 軸')
plt.ylabel('Y 軸')
plt.grid(True) # 添加網格線
plt.show()
