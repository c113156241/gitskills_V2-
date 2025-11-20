import matplotlib.pyplot as plt
import numpy as np
plt.rcParams['font.sans-serif'] ='Microsoft JhengHei'
plt.rcParams['axes.unicode_minus'] = False 
plt.rcParams['font.size']=12
plt.ion()  # 開啟互動模式
x, y = [], []
fig, ax = plt.subplots() # 建立圖表和座標軸 與subplot的差異為 
for i in range(50):
    x.append(i)
    y.append(np.sin(i * np.pi / 10))  # 模擬感測器資料
    
    ax.cla()  # 清除前一張圖
    ax.plot(x, y, 'b-', linewidth=2) # 繪製折線圖
    ax.set_title("即時更新折線圖 (Interactive Mode)")
    ax.set_xlabel("時間步")
    ax.set_ylabel("sin(x)")
    plt.pause(0.1)  # 暫停 0.1 秒刷新畫面 這行也會有顯示效果，可以省略 plt.show()
plt.ioff()
plt.show()  # 最後顯示圖表

