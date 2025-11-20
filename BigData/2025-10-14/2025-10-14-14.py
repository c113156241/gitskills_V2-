import numpy as np
import matplotlib.pyplot as plt
plt.rcParams['font.sans-serif'] ='Microsoft JhengHei'
plt.rcParams['axes.unicode_minus'] = False 
plt.rcParams['font.size']=12
x = np.linspace(-2*np.pi, 2*np.pi, 500)  # 在 -2π 到 2π 之間產生 400 個點
plt.plot(x, np.sin(x), color='b', linewidth=3, label='sin(x)')  # 繪製 sin(x)   x軸範圍-2π到2π，400個點
plt.plot(x, np.sin(2*x), color='r', linestyle='--', label='sin(2x)')  # 繪製 sin(2x)
plt.plot(x, np.sin(0.5*x), color='g', linestyle=':', label='sin(0.5x)')  # 繪製 sin(0.5x)
plt.title('不同頻率的正弦波')
plt.xlabel('x')
plt.ylabel('f(x)')
plt.legend()  # 顯示圖例
plt.grid(True) # 添加網格線
plt.show()