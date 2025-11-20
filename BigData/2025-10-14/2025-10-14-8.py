import numpy as np
import matplotlib.pyplot as plt
mu, sigma = 0, 0.1
s = np.random.normal(mu, sigma, 1000)    #產生常態分布亂數 (平均值,標準差,數據數量)
plt.hist(s) # 繪製直方圖，預設分成10組
plt.hist(s, 30) #分成 30 組  (bins=30)區間數量
plt.show()