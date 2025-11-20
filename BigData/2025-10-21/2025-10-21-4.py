import math
import matplotlib.pyplot as plt
import matplotlib.animation as animation
# 建立圖表物件
fig, ax = plt.subplots()  
# 設定座標軸範圍
ax.set_xlim(0, 20)             # X 軸範圍：0～20
ax.set_ylim(-1.5, 1.5)         # Y 軸範圍：-1.5～1.5
# 產生資料：使用串列生成式建立 0～20 共 100 筆數據
n = [i / 5 for i in range(100)]
# 初始化資料容器
x, y = [], []
# 建立折線圖物件，並指定 line 變數保存
line, = ax.plot(x, y, color='royalblue', linewidth=2)
def run(data):
    x.append(data) 
    y.append(math.sin(data)) 
    line.set_data(x, y)
    return line,               # 回傳 line 物件（動畫更新所需）
# 建立動畫物件
ani = animation.FuncAnimation(
    fig, run, frames=n, interval=30, blit=True
)
# 將動畫輸出成 GIF 檔案
ani.save('animation.gif', writer='pillow', fps=30)
# 顯示圖形
plt.title("正弦波折線動態動畫", fontsize=14)
plt.xlabel("x 軸")
plt.ylabel("sin(x)")
plt.grid(True)
plt.show()