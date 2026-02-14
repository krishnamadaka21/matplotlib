from matplotlib import pyplot as plt
####################################----- 4. Scatter Plot -----####################################
"""
Scatter Plot — Simple Explanation
    A scatter plot is a type of graph that shows the relationship between two variables using dots.

Key Points:
    Feature	    Description
    Type	    2D Plot (X vs Y)
    Each dot	Represents one data point
    Used for	Seeing correlation, trends, clusters, or outliers
    Axes	    Both X and Y must be numeric (continuous)

Example:
    Let’s say you have:
        X = [1, 2, 3, 4, 5] (Study hours)
        Y = [2, 4, 5, 4, 5] (Test scores)
    A scatter plot will place a dot for each (x, y) pair.
What It Shows:
    If dots form a line going upward → positive correlation
    If dots go downward → negative correlation
    If dots are random → no clear relationship

Quick Summary for AIML:
    Scatter plot helps visualize the relationship or pattern between two numeric variables. 
    It’s especially useful in regression, clustering, and outlier detection.
"""
# x = [1, 2, 3, 4, 5]
# y = [2, 4, 5, 4, 5]
#
# plt.scatter(x, y, color='blue', marker='o')
# plt.title("Scatter Plot: Study Hours vs Scores")
# plt.xlabel("Study Hours")
# plt.ylabel("Test Scores")
# plt.grid(True)
# plt.show()

##--positive correlation
# x=[1,2,3,4,5]
# y=[5,6,7,8,9]
# plt.scatter(x,y)
# plt.title('Scatter Plot')
# plt.show()

##--negative correlation
# x=[1,2,3,4,5]
# y=[10,9,8,7,6]
# plt.scatter(x,y)
# plt.title('Scatter Plot')
# plt.show()

##-- random dots(no clear relationship)
# x=[1,2,3,4,5]
# y=[5,4,8,6,7]
# plt.scatter(x,y)
# plt.title('Scatter Plot')
# plt.show()

"""
parameters:
        color(c),marker,s,alpha,edgecolor,facecolor,linewidth(lw)
"""
# x=[1,2,3,4,5]
# y=[6,7,8,9,10]
# y1=[10,9,8,7,6]
# plt.scatter(x,y)
# plt.scatter(x,y1)
# plt.show()

##-- color
# x=[1,2,3,4,5]
# y=[6,7,8,9,10]
# y1=[10,9,8,7,6]
# plt.scatter(x,y,color='r')
# plt.scatter(x,y1,c='g')
# plt.show()

##-- marker
# x=[1,2,3,4,5]
# y=[6,7,8,9,10]
# y1=[10,9,8,7,6]
# plt.scatter(x,y,color='r',marker='^')
# plt.scatter(x,y1,color='g',marker='v')
# plt.show()

##-- size
# x=[1,2,3,4,5]
# y=[6,7,8,9,10]
# y1=[10,9,8,7,6]
# plt.scatter(x,y,color='r',marker='^',s=20)
# plt.scatter(x,y1,color='g',marker='v',s=10)
# plt.show()

##-- alpha
## alpha means visibility of point
# x=[1,2,3,4,5]
# y=[6,7,8,9,10]
# y1=[10,9,8,7,6]
# plt.scatter(x,y,color='r',marker='^',alpha=0.8)
# plt.scatter(x,y1,color='g',marker='v',alpha=0.2)
# plt.show()

##-- edgecolor and facecolor
# x=[1,2,3,4,5]
# y=[6,7,8,9,10]
# y1=[10,9,8,7,6]
# plt.scatter(x,y,edgecolor='r',facecolor='k')
# plt.scatter(x,y1,edgecolor='g',facecolor='w')
# plt.show()

##-- linewidth
# x=[1,2,3,4,5]
# y=[6,7,8,9,10]
# y1=[10,9,8,7,6]
# plt.scatter(x,y,edgecolor='r',facecolor='k',linewidth=40)
# plt.scatter(x,y1,lw=20)
# plt.show()

##--- colorbar and colormap(cmap)
"""
cmap – Color Map
    cmap (color map) is used to map numeric data to a color gradient.
    Common colormaps: "viridis", "plasma", "coolwarm", "inferno", "jet", etc.
    
colorbar – Shows Color Scale
    plt.colorbar() displays the legend bar beside the plot.
    It helps you understand the meaning of the colors (especially when c is numeric).  
    
Popular Color Maps
    Sequential (good for quantity)  	Diverging (good for +ve/-ve)	Categorical
    'viridis' (default)             	'coolwarm'	                        'tab10'
    'plasma'	                        'RdBu'	                            'Set1'
    'inferno'	                        'bwr'	                            'Pastel1'
    'magma'                     	    'PiYG'	                            'Accent'      
"""
# x=[1,2,3,4,5,6]
# y=[7,8,9,10,11,12]
# colors=['red','green','blue','yellow','orange','black']
# sizes=[20,140,120,90,42,21]
# plt.scatter(x,y,c=colors,s=sizes)
# plt.show()

# x=[1,2,3,4,5,6]
# y=[7,8,9,10,11,12]
# colors=[10,20,40,11,45,29]  ##--colors can be sequence of numbers
# sizes=[20,140,120,90,42,21]
# plt.scatter(x,y,c=colors,s=sizes)
# plt.colorbar()
# plt.show()

###--- categorical cmap
# x=[1,2,3,4,5,6]
# y=[7,8,9,10,11,12]
# colors=[10,20,40,11,45,29]
# sizes=[20,140,120,90,42,21]
# plt.scatter(x,y,c=colors,s=sizes,cmap='Accent')
# plt.colorbar()
# plt.show()

###--- diverging cmap
# x=[1,2,3,4,5,6]
# y=[7,8,9,10,11,12]
# colors=[10,20,40,11,45,29]
# sizes=[20,140,120,90,42,21]
# plt.scatter(x,y,c=colors,s=sizes,cmap='bwr')
# plt.colorbar()
# plt.show()

###--- sequential cmap
# x=[1,2,3,4,5,6]
# y=[7,8,9,10,11,12]
# colors=[10,20,40,11,45,29]
# sizes=[20,140,120,90,42,21]
# plt.scatter(x,y,c=colors,s=sizes,cmap='magma')
# plt.colorbar()
# plt.show()

"""
Summary:
Can use cmap & colorbar         	Example Plots
    ✅ Yes	                    scatter(), imshow(), contourf()
    ⚠️ Workaround Needed	    bar(), pie()
    ❌ Not useful            	plot(), boxplot()
"""
