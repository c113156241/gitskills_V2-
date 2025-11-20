import matplotlib.pyplot as plt
plt.rcParams['font.sans-serif'] ='Microsoft JhengHei'
plt.rcParams['axes.unicode_minus']=False
x = ['第一季', '第二季', '第三季', '第四季']   #index
s = [20000,15000,17000, -8000] #value

colors = ['green' if value > 0 else 'red' for value in s]
plt.barh(x, s, color=colors)   # 水平長條圖
plt.ylabel('季別')
plt.xlabel('損益金額（元）')
plt.title('今年度各季營業損益概況')
# 在長條上顯示金額
for index, value in enumerate(s):
    plt.text(value, index, f'{value:,}', va='center',      #va=上下對齊方式，ha=左右對齊方式，fontsize=字型大小
             ha='left' if value > 0 else 'right', fontsize=10)  # 顯示數值在長條上，根據正負值調整位置與對齊方式與字型大小
plt.show()

