import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation
plt.rcParams['font.sans-serif'] ='Microsoft JhengHei'
plt.rcParams['axes.unicode_minus'] = False 
# 建立畫布與座標軸範圍
fig, ax = plt.subplots()
ax.set_xlim(0, 10) # X 軸範圍 0~10
ax.set_ylim(0, 10) # Y 軸範圍 0~10
ax.set_title("基本散點圖動畫", fontproperties=None)
# 初始化散點物件，先建立空的 scatter
scat = ax.scatter([], [], s=100, color='red')

# 初始化函式：設定動畫開始時的狀態
def init():
    scat.set_offsets(np.empty((0, 2)))  # 空的 2D 陣列避免錯誤 
    return scat
# 更新函式：每一幀要顯示的內容
def update(frame):
    x = frame # X 座標
    y = np.sin(frame) + 5  # Y 座標（讓它上下震動）
    scat.set_offsets([[x, y]])  # 更新散點位置
    return scat
# 建立動畫物件
ani = animation.FuncAnimation(
    fig, # 指定繪圖畫布
    update, # 每幀執行的函式
    init_func=init, # 初始化函式
    frames=np.linspace(0, 10, 50),  # 幀數（可迭代資料）x:0~10 共50幀 
    interval=200, # 每幀間隔 200 毫秒
    repeat=False
)
# 若想將動畫儲存為 GIF，可加上以下程式：
# ani.save("scatter_animation.gif", writer="pillow", fps=10)
plt.show()