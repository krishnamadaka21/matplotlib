from shutil import which

from matplotlib import pyplot as plt
from setuptools.command.rotate import rotate

######################################----- ticks -----######################################
##-- a plot without ticks
# x=[1,2,3,4]
# y=[10,20,25,30]
# plt.plot(x,y)
# plt.show()

##-- a plot with ticks
# x=[1,2,3,4]
# y=[10,20,25,30]
# plt.plot(x,y)
# plt.xticks(x)
# plt.yticks(y)
# plt.show()

######################################----- label -----######################################
##-- a plot without label
# x=[1,2,3,4]
# y=[10,20,25,30]
# plt.plot(x,y)
# plt.show()

##-- a plot with label
# x=[1,2,3,4]
# y=[10,20,25,30]
# plt.plot(x,y)
# plt.xlabel('X-axis')
# plt.ylabel('Y-axis')
# plt.show()


######################################----- lim -----######################################

##-- a plot without lim
# x=[1,2,3,4]
# y=[10,20,25,30]
# plt.plot(x,y)
# plt.show()

##-- a plot with lim
# x=[1,2,3,4]
# y=[10,20,25,30]
# plt.plot(x,y)
# plt.xlim(0,5)
# plt.ylim(10,35)
# plt.show()

# x=[1,2,3,4]
# y=[10,20,25,30]
# plt.plot(x,y)
# plt.xlim([0,5])
# plt.ylim([10,35])
# plt.show()

###--- plt.axis([xmin, xmax, ymin, ymax])  # Sets all limits at once
# x=[1,2,3,4]
# y=[10,20,25,30]
# plt.plot(x,y)
# plt.axis([0,5,10,35])
# plt.show()

######################################----- more about ticks -----######################################
"""1. Set Tick Positions – xticks() and yticks()
        You can specify where you want ticks to appear.
"""
# plt.xticks([0, 1, 2, 3])
# plt.yticks([10, 20, 30])
# plt.show()
"""
2. Set Custom Tick Labels
    You can assign custom text to ticks.
"""
# x=[1,2,3,4]
# y=[10,20,25,30]
# plt.plot(x,y)
# plt.xticks(x,['first','second','third','fourth'])
# plt.yticks(y,['A','B','C','D'])
# plt.show()
"""
3. Rotate Tick Labels
    For better readability.
"""
# x=[1,2,3,4]
# y=[10,20,25,30]
# plt.plot(x,y)
# plt.xticks(rotation=45)
# plt.yticks(rotation=45)
# plt.show()
"""
4. Font and Style of Tick Labels
    You can change font size, weight, family, etc.
"""
# x=[1,2,3,4]
# y=[10,20,25,30]
# plt.plot(x,y)
# plt.xticks(x,fontstyle='italic',fontweight='bold',fontsize=10,color='r',family='serif')
# plt.yticks(y,fontstyle='italic',fontweight='bold',fontsize=10,color='r',family='sans-serif')
# plt.show()
"""
5. Tick Direction and Length
    Control the appearance of ticks using tick_params().
    axis: Literal["both", "x", "y"] = "both"
    1.major(default)
        plt.tick_params(which='major')
    1.minor
        plt.tick_params(which='minor')    
"""
#######################-- major
###--- direction
# x=[1,2,3,4]
# y=[10,20,25,30]
# plt.plot(x,y)
# plt.tick_params(direction='in')
# plt.show()

###--- length and width
# x=[1,2,3,4]
# y=[10,20,25,30]
# plt.plot(x,y)
# plt.tick_params(axis='x',length=20,width=5)
# plt.show()
#
# x=[1,2,3,4]
# y=[10,20,25,30]
# plt.plot(x,y)
# plt.tick_params(length=20,width=5)
# plt.show()

###--- color
# x=[1,2,3,4]
# y=[10,20,25,30]
# plt.plot(x,y)
# plt.tick_params(length=20,width=5,color='green')
# plt.show()

#######################-- minor
"""
What are Minor Ticks?
    Major ticks: Default, main tick marks (e.g., 0, 1, 2…).
    Minor ticks: Smaller tick marks between the major ones, used for more granular scale.
    You don’t set their values directly — Matplotlib calculates them automatically.
"""
###--- direction
# x=[1,2,3,4]
# y=[10,20,25,30]
# plt.plot(x,y)
# plt.minorticks_on()
# plt.tick_params(direction='in',which='minor')
# plt.show()

###--- length and width
# x=[1,2,3,4]
# y=[10,20,25,30]
# plt.plot(x,y)
# plt.minorticks_on()
# plt.tick_params(axis='x',which='minor',direction='in',length=20,width=5)
# plt.show()

# x=[1,2,3,4]
# y=[10,20,25,30]
# plt.plot(x,y)
# plt.minorticks_on()
# plt.tick_params(length=20,width=5,which='minor')
# plt.show()

###--- color
# x=[1,2,3,4]
# y=[10,20,25,30]
# plt.plot(x,y)
# plt.minorticks_on()
# plt.tick_params(length=20,width=5,color='green',which='minor')
# plt.show()

