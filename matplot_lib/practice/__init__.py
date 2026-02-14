from matplotlib import pyplot as plt
import numpy as np
x=np.array([-9,-8,-7,-6,-5,-4,-3,-2,-1,0,1,2,3,4,5,6,7,8,9])
sigmoid=1/(1+np.exp(-x))
plt.plot(x,sigmoid)
plt.xticks(x)
# plt.ylim(0,1)
plt.show()


