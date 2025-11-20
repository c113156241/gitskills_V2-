import matplotlib.pyplot as plt
x=[1,2,3,4,5,6,7,8,9,10,11,12]
y=[16800,20000,21600,25400,12800,20000,25000,14600,32800,25400,18000,10600]
plt.plot(x, y, marker='d',ms=10, mfc='r', mec='b')  # marker:標記形狀, ms:標記大小, mfc:標記填充顏色, mec:標記邊框顏色
plt.xlabel('month')
plt.ylabel('salary income')
plt.title('the income for each month')
plt.show()