import matplotlib.pyplot as plt
import numpy as np
x = np.linspace(-2*np.pi, 2*np.pi, 100) # 在 -2π 到 2π 之間產生 100 個點
s, c=np.sin(x), np.cos(x) # 計算正弦值和餘弦值
plt.plot(x, s)  # 繪製正弦曲線
plt.plot(x, c)  # 繪製餘弦曲線
plt.xticks([-2*np.pi,-np.pi,0, np.pi, 2*np.pi],['-$2\pi$', '-$\pi$','0', '$\pi$', '$2\pi$']) # 自訂 x 軸標籤
plt.legend(['sin','cos'],loc=3,fontsize='xx-large',edgecolor='y',facecolor='w') # loc:圖例位置, edgecolor:邊框顏色, facecolor:背景顏色
plt.show()