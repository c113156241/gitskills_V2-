import matplotlib.pyplot as plt
plt.rcParams['font.sans-serif'] ='Microsoft JhengHei'
plt.rcParams['axes.unicode_minus']=False
plt.rcParams['font.size']=15
grade = [90,72,45,18,13,81,65,68,73,84,75,79,58,78,96,100,98,64,43,2,63,71,27,35,45,65]
n, b, p=plt.hist(grade, bins = [0,10,20,30,40,50,60,70,80,90,100], edgecolor = 'r')  #n:每個區間的人數, b:區間, p:長條圖物件(顏色)
a=0
for i in range(len(n)):  
    plt.text(b[i]+5, n[i], int(n[i]), ha='center', va='bottom', fontsize=12)  #控制長條圖字體(左右位置,高度,要顯示的數值,水平對齊,垂直對齊,字型大小)
    a=a+1    #對表格沒影響 (供理解區間數量)                                       #因是長條圖所以高度用n[i]與其數值int(n[i])等比例增加與減少
    print(n[i]) #對表格沒影響 (每個區間人數)

print(a) #區間數量 = 10

plt.title('全班成績直方圖分布圖')
plt.xlabel('考試分數')
plt.ylabel('人數統計')
plt.show()