import matplotlib.pyplot as plt
fig = plt.figure(figsize=(6,6))
ax = plt.subplot(projection='3d')
x = [2,4,6,8,10]
y1 = 10
y2 = 13
y3 = 16
z = 1
ax.bar3d(x,y1,z,dx=1,dy=1,dz=[5,4,3,2,1]) #dx:柱子在x方向的寬度 dy:柱子在y方向的寬度 dz:柱子在z方向的高度  bar3d:繪製3D長條圖
ax.bar3d(x,y2,z,dx=1,dy=1,dz=[1,2,3,2,1])
ax.bar3d(x,y3,z,dx=1,dy=1,dz=[1,4,3,2,4])
plt.show()
