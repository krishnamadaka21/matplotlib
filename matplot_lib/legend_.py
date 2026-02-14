from matplotlib import pyplot as plt
##-- legend
"""
useful parameters:
        loc,title,frameaplpha,shadow,facecolor,edgecolor,fontsize
"""
##-- loc
"""        
Customize the Legend

plt.legend(loc='upper left')
    loc Value	    Position
    'upper right'	Top right (default)
    'upper left'	Top left
    'lower left'	Bottom left
    'lower right'	Bottom right
    'center'	    Center
    'best'	        Automatically best position
    
Numerical loc values and their meanings:
    loc value	    Position
      0	         Best (auto-placement)
      1	         Upper right
      2	         Upper left
      3        	 Lower left
      4	         Lower right
      5	         Right
      6	         Center left
      7	         Center right
      8	         Lower center
      9	         Upper center
      10	     Center    
"""

"""Note: without label in plt.plot() legend box will not be show the colours of plots """
# x=[1,2,3,4,5]
# y1=[10,12,5,8,7]
# y2=[8,10,3,6,5]
# plt.plot(x,y1,color='red',linestyle='--')
# plt.plot(x,y2,color='green',linestyle='-.')
# plt.title('Line Plot')
# plt.xlabel('X-axis')
# plt.ylabel('Y-axis')
# plt.legend(title='Legend title')
# plt.show()
#
# x=[1,2,3,4,5]
# y1=[10,12,5,8,7]
# y2=[8,10,3,6,5]
# plt.plot(x,y1,color='red',linestyle='--',label='Curve-1')
# plt.plot(x,y2,color='green',linestyle='-.',label='Curve-2')
# plt.title('Line Plot')
# plt.xlabel('X-axis')
# plt.ylabel('Y-axis')
# plt.legend(title='Legend title')
# plt.show()

#
# x=[1,2,3,4,5]
# y1=[10,12,5,8,7]
# y2=[8,10,3,6,5]
# plt.plot(x,y1,color='red',linestyle='--',label='Curve-1')
# plt.plot(x,y2,color='green',linestyle='-.',label='Curve-2')
# plt.title('Line Plot')
# plt.xlabel('X-axis')
# plt.ylabel('Y-axis')
# plt.legend(title='Legend title',loc='upper left')
# plt.show()

##-- framealpha
"""
framealpha:
    framealpha in the legend() function refers to the transparency level of the legend box background.
framealpha:
    Type: float
    Range: 0.0 (fully transparent) to 1.0 (fully opaque)
    Used in: plt.legend() or ax.legend()
Summary:
    framealpha value	Effect on legend box
        1.0	                Fully opaque
        0.5	                Semi-transparent
        0.0	                Fully transparent     
"""
# x=[1,2,3,4,5]
# y1=[10,12,5,8,7]
# y2=[8,10,3,6,5]
# plt.plot(x,y1,color='red',linestyle='--',label='Curve-1')
# plt.plot(x,y2,color='green',linestyle='-.',label='Curve-2')
# plt.title('Line Plot')
# plt.xlabel('X-axis')
# plt.ylabel('Y-axis')
# plt.legend(title='Legend title',framealpha=1)
# plt.show()

##-- shadow
"""
shadow:
    the shadow parameter in legend() adds a shadow effect to the legend box.

shadow:
    Type: bool (True or False)
    Default: False
    Effect: Adds a drop shadow behind the legend box when set to True

"""
# x=[1,2,3,4,5]
# y1=[10,12,5,8,7]
# y2=[8,10,3,6,5]
# plt.plot(x,y1,color='red',linestyle='--',label='Curve-1')
# plt.plot(x,y2,color='green',linestyle='-.',label='Curve-2')
# plt.title('Line Plot')
# plt.xlabel('X-axis')
# plt.ylabel('Y-axis')
# plt.legend(title='Legend title',framealpha=1,shadow=True)
# plt.show()

##-- fancybox
"""
fancybox:
    the fancybox parameter in legend() controls whether the legend box has rounded corners (a "fancy" box) or not.
fancybox:
    Type: bool (True or False)
    Effect:
        True → legend box has rounded corners
        False → legend box has square (rectangular) corners
"""
# default value of fancybox is True

# x=[1,2,3,4,5]
# y1=[10,12,5,8,7]
# y2=[8,10,3,6,5]
# plt.plot(x,y1,color='red',linestyle='--',label='Curve-1')
# plt.plot(x,y2,color='green',linestyle='-.',label='Curve-2')
# plt.title('Line Plot')
# plt.xlabel('X-axis')
# plt.ylabel('Y-axis')
# plt.legend(title='Legend title',framealpha=1,fancybox=False)
# plt.show()

##-- facecolor

# x=[1,2,3,4,5]
# y1=[10,12,5,8,7]
# y2=[8,10,3,6,5]
# plt.plot(x,y1,color='red',linestyle='--',label='Curve-1')
# plt.plot(x,y2,color='green',linestyle='-.',label='Curve-2')
# plt.title('Line Plot')
# plt.xlabel('X-axis')
# plt.ylabel('Y-axis')
# plt.legend(title='Legend title',facecolor='r')
# plt.show()

##-- edgecolor
# x=[1,2,3,4,5]
# y1=[10,12,5,8,7]
# y2=[8,10,3,6,5]
# plt.plot(x,y1,color='red',linestyle='--',label='Curve-1')
# plt.plot(x,y2,color='green',linestyle='-.',label='Curve-2')
# plt.title('Line Plot')
# plt.xlabel('X-axis')
# plt.ylabel('Y-axis')
# plt.legend(title='Legend title',edgecolor='g',facecolor='r')
# plt.show()


import numpy as np
x=np.arange(1,6)
y1=x**2
y2=x**3
plt.plot(x,y1,x,y2)
plt.legend(['square','cube'],loc=9)
plt.show()


##-- 1. Using a label list in a loop:

# labels = ['Line A', 'Line B', 'Line C']
# data = [[1, 2, 3], [3, 2, 1], [2, 3, 1]]
#
# for i in range(len(data)):
#     plt.plot(data[i], label=labels[i])
#
# plt.legend()
# plt.show()
#
# ##-- 2. Assign labels after plotting:
#
# line1, = plt.plot([1, 2, 3])
# line2, = plt.plot([3, 2, 1])
# line3, = plt.plot([2, 3, 1])
#
# labels = ['First', 'Second', 'Third']
# plt.legend([line1, line2, line3], labels)
# plt.show()
