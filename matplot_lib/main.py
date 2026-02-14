from matplotlib import pyplot as plt
# x=[1,0,-1,0,0]
# y=[0,1,0,-1,0]
# plt.scatter(x,y)
# plt.xlim(-1.2,1.2)
# plt.ylim(-1.2,1.2)
# plt.show()
x=[1,0,1,0,0]
y=[0,0,0,0,0]
z=[0,1,0,1,0]
fig=plt.figure()
ax=plt.axes(projection='3d')
ax.scatter(x,y,z)
ax.set_xlim(-1,5)
ax.set_ylim(-1,5)
ax.set_zlim(-1,5)
plt.show()