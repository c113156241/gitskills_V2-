import matplotlib.pyplot as plt
import random
fig = plt.figure(figsize=(10,8)) # 設定圖表大小 figsize=(寬,高)
ax = plt.subplot(projection='3d') # 建立3D子圖
x1 = [random.randint(0,100) for i in range(5000)] # 產生5000個0到100的隨機整數
x2 = [random.randint(100,200) for i in range(5000)] # 產生5000個100到200的隨機整數
x3 = [random.randint(200,300) for i in range(5000)] # 產生5000個200到300的隨機整數
y = [random.randint(0,100) for i in range(5000)] # 產生5000個0到100的隨機整數
z = [random.randint(0,100) for i in range(5000)] # 產生5000個0到100的隨機整數
ax.scatter(x1,y,z,s=30,c=z,cmap='Reds') # s:點的大小 c:點的顏色 cmap:顏色地圖 scatter:繪製散點圖
ax.scatter(x2,y,z,s=30,c=z,cmap='Blues')
ax.scatter(x3,y,z,s=30,c=z,cmap='Greens')
plt.show()
