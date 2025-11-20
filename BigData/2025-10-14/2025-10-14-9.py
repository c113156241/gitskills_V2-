import numpy as np
import matplotlib.pyplot as plt
plt.rcParams['font.sans-serif'] ='Microsoft JhengHei'
plt.rcParams['font.size']=12
x1 = np.random.normal(0, 1, 1000) #產生常態分布亂數 (平均值,標準差,數據數量)
x2 = np.random.normal(2, 1, 1000)
plt.hist([x1, x2],  bins=30, color=['skyblue', 'orange'], edgecolor='black', label=['樣本A', '樣本B'])#(x1,x2)兩組資料
plt.legend()   #顯示圖例
plt.title('兩組資料分布比較')
plt.show()
