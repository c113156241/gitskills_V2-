import matplotlib.pyplot as plt
import numpy as np
 
x = np.linspace(0, 30, 20)  # 在 0 到 30 之間產生 20 個點
y = 3*x+2
plt.plot(x,y,color='red')
plt.xlabel('x')
plt.ylabel('y')
plt.title('Unary equation')
plt.grid(True, which='major')  # 移除已棄用的 b 參數
plt.show()
