def simple_plot():
   plt.figure(figsize=(8, 6), dpi=80) # 設定畫布大小與解析度
   plt.ion()
    # 進入循環，模擬資料動態變化
   for index in range(200):
    # 清除前一張圖的內容（保留畫布）
        if not plt.get_fignums():  # 如果沒有打開的圖表窗口，跳出迴圈
            break
        plt.cla()
    # 設定標題與網格線
        plt.title("動態曲線圖")
        plt.grid(True)  # 顯示背景格線
        x = np.linspace(-np.pi + 0.1*index, np.pi + 0.1*index, 256, endpoint=True)
        y_cos, y_sin = np.cos(x), np.sin(x)
        plt.xlabel("X軸")
        plt.xlim(-4 + 0.1*index, 4 + 0.1*index)  # 動態調整 X 軸範圍
        plt.xticks(np.linspace(-4 + 0.1*index, 4 + 0.1*index, 9, endpoint=True))
        plt.ylabel("Y軸")
        plt.ylim(-1.0, 1.0)  # 固定 Y 軸顯示範圍
        plt.yticks(np.linspace(-1, 1, 9, endpoint=True))
        plt.plot(x, y_cos, "b--", linewidth=2.0, label="cos")
        plt.plot(x, y_sin, "g-", linewidth=2.0, label="sin")
# loc 參數控制圖例位置，例如 upper、lower、left、right、center 等
        plt.legend(loc="upper left", shadow=True)    
# 暫停 0.1 秒，以便刷新畫面（形成動畫效果）
        plt.pause(0.1)
# 關閉互動模式，恢復靜態模式
   plt.ioff()
   plt.show()  # 最後顯示圖表
import matplotlib.pyplot as plt
import numpy as np
plt.rcParams['font.sans-serif'] ='Microsoft JhengHei'
plt.rcParams['axes.unicode_minus'] = False
simple_plot()