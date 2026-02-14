import matplotlib.pyplot as plt
from matplotlib.lines import lineStyles

####################################----- 1.Line Plot -----####################################

# x=[1,2,3,4]
# y=[1,2,3,4]
# plt.plot(x,y)
# plt.show()

# x=[1,2,3,4,5]
# y=[10,12,5,8,7]
# plt.plot(x,y)
# plt.title('Line Plot')
# plt.xlabel('X-axis')
# plt.ylabel('Y-axis')
# plt.show()

##-- loc
"""
loc in title,xlable,ylabel
    position of text
    default center 
    it can be right,left for title and xlable
    for ylabel top and bottom also possible
"""

# x=[1,2,3,4,5]
# y=[10,12,5,8,7]
# plt.plot(x,y)
# plt.title('Line Plot',loc='left')
# plt.xlabel('X-axis',loc='right')
# plt.ylabel('Y-axis',loc='top')
# plt.show()

##-- grid
"""
Grid:
    In a plot, a grid is a set of horizontal and vertical lines that help you read the values of the points more easily.
    Grids act like background guides on the graph.
"""

# x=[1,2,3,4,5]
# y=[10,12,5,8,7]
# plt.plot(x,y)
# plt.title('Line Plot')
# plt.xlabel('X-axis')
# plt.ylabel('Y-axis')
# plt.grid()
# plt.show()

# x=[1,2,3,4,5]
# y=[10,12,5,8,7]
# plt.plot(x,y)
# plt.title('Line Plot')
# plt.xlabel('X-axis')
# plt.ylabel('Y-axis')
# plt.grid(True)
# plt.show()

# x=[1,2,3,4,5]
# y=[10,12,5,8,7]
# plt.plot(x,y)
# plt.title('Line Plot')
# plt.xlabel('X-axis')
# plt.ylabel('Y-axis')
# plt.grid(True,axis='y')
# plt.show()

# x=[1,2,3,4,5]
# y=[10,12,5,8,7]
# plt.plot(x,y)
# plt.title('Line Plot')
# plt.xlabel('X-axis')
# plt.ylabel('Y-axis')
# plt.grid(True,axis='x',ls='--')
# plt.show()

# x=[1,2,3,4,5]
# y=[10,12,5,8,7]
# plt.plot(x,y)
# plt.title('Line Plot')
# plt.xlabel('X-axis')
# plt.ylabel('Y-axis')
# plt.grid(True,axis='x',ls='--',lw=5,color='g')
# plt.show()

# plt.plot([10,20,30,40,50],marker='o')
# plt.title('Line Plot')
# plt.xlabel('X-axis')
# plt.ylabel('Y-axis')
# plt.grid(True,axis='x')
# plt.show()


##--color
"""
color:
    color controls the appearance of the line or marker in your plot. You can set it using:
            Color names (e.g., 'red', 'blue')
            Short color codes (e.g., 'r', 'g', 'b')
            Hex codes (e.g., '#FF5733')
            RGB values (e.g., (0.5, 0.2, 0.8))
            
Short Color Codes
    Code	Color
    'r'	    Red
    'g' 	Green
    'b' 	Blue
    'c'	    Cyan
    'm'	    Magenta
    'y' 	Yellow
    'k'	    Black
    'w'	    White
    
using names:        
    plt.plot(x, y, color='blue', linestyle='--', marker='s')
using  Short color codes:    
    plt.plot(x, y, color='b', linestyle='--', marker='s')
using Hex codes:    
    plt.plot(x, y, color='#FF5733')  # Bright orange
using RGB values:        
    plt.plot(x, y, color='blue', linestyle='--', marker='s')  
"""
# x=[1,2,3,4,5]
# y=[10,12,5,8,7]
# plt.plot(x,y,color='red')
# plt.title('Line Plot')
# plt.xlabel('X-axis')
# plt.ylabel('Y-axis')
# plt.show()

# x=[1,2,3,4,5]
# y=[10,12,5,8,7]
# plt.plot(x,y,c='g')
# plt.title('Line Plot')
# plt.xlabel('X-axis')
# plt.ylabel('Y-axis')
# plt.show()

# x=[1,2,3,4,5]
# y=[10,12,5,8,7]
# plt.plot(x,y,c='k')
# plt.title('Line Plot')
# plt.xlabel('X-axis')
# plt.ylabel('Y-axis')
# plt.show()

# x=[1,2,3,4,5]
# y=[10,12,5,8,7]
# plt.plot(x,y,color='#FF5733')
# plt.title('Line Plot')
# plt.xlabel('X-axis')
# plt.ylabel('Y-axis')
# plt.show()



##--linestyle
"""
linestyle:
    line style controls how the lines are drawn in a plot — solid, dashed, dotted, etc. 
    It changes the appearance of the connecting lines between points in a line plot.

Common Line Styles
    Line Style Code 	        Description 	Example
        '-'	 or 'solid'         Solid line	    ───────(by default)
        '--' or 'dashed'       	Dashed line	    – – – –
        '-.' or 'dashdot'	    Dash-dot line	– · – ·
        ':'	 or 'dotted'        Dotted line  	·······

"""
# x=[1,2,3,4,5]
# y=[10,12,5,8,7]
# plt.plot(x,y,color='red',linestyle='--')
# plt.title('Line Plot')
# plt.xlabel('X-axis')
# plt.ylabel('Y-axis')
# plt.show()

# x=[1,2,3,4,5]
# y=[10,12,5,8,7]
# plt.plot(x,y,color='red',linestyle='--',linewidth=4)
# plt.title('Line Plot')
# plt.xlabel('X-axis')
# plt.ylabel('Y-axis')
# plt.show()

# x=[1,2,3,4,5]
# y=[10,12,5,8,7]
# plt.plot(x,y,c='red',ls='--',lw=4)
# plt.title('Line Plot')
# plt.xlabel('X-axis')
# plt.ylabel('Y-axis')
# plt.show()

# x=[1,2,3,4,5]
# y=[10,12,5,8,7]
# plt.plot(x,y,marker='o',ls='dotted')
# plt.title('Line Plot')
# plt.xlabel('X-axis')
# plt.ylabel('Y-axis')
# plt.show()

# x=[1,2,3,4,5]
# y=[10,12,5,8,7]
# plt.plot(x,y,marker='o',ls='None')
# plt.title('Line Plot')
# plt.xlabel('X-axis')
# plt.ylabel('Y-axis')
# plt.show()
##--marker
"""
marker:
    a marker is a symbol used to highlight each individual data point in a plot — especially in line or scatter plots.
Common Marker Styles
    Marker Code	Description	    Shape
    'o'     	Circle	        🔵
    '.'	        Point	        •
    ','     	Pixel	        ░(by default)
    'x'	           X	        ✖
    '+'	        Plus	        ➕
    '^'	        Triangle up 	🔺
    'v'	        Triangle down	🔻
    's'	        Square	        ◼   ️
    'D'	        Diamond	        🔷
    'h'	        Hexagon	         ⬡
    'p'         pentagon         
    '|'         vertical line
    '_'         horizontal line

Full Customization Example

    plt.plot(x, y, marker='s', markersize=10, markerfacecolor='red', markeredgecolor='black')
    This uses:
            's' for square marker
            markersize=10 — size of the marker
            markerfacecolor='red' — fill color
            markeredgecolor='black' — border color
"""
# x=[1,2,3,4,5]
# y=[10,12,5,8,7]
# plt.plot(x,y,color='red',linestyle='-',marker='o')
# plt.title('Line Plot')
# plt.xlabel('X-axis')
# plt.ylabel('Y-axis')
# plt.show()


# x=[1,2,3,4,5]
# y=[10,12,5,8,7]
# plt.plot(x,y,color='red',linestyle='--',marker='.',markerfacecolor='black')
# plt.title('Line Plot')
# plt.xlabel('X-axis')
# plt.ylabel('Y-axis')
# plt.show()

# x=[1,2,3,4,5]
# y=[10,12,5,8,7]
# plt.plot(x,y,color='red',linestyle='-.',marker='.',markersize=20,markerfacecolor='black',markeredgecolor='green')
# plt.title('Line Plot')
# plt.xlabel('X-axis')
# plt.ylabel('Y-axis')
# plt.show()

# x=[1,2,3,4,5]
# y=[10,12,5,8,7]
# plt.plot(x,y,color='red',linestyle='-',marker='.',ms=10,mfc='black',mec='green')
# plt.title('Line Plot')
# plt.xlabel('X-axis')
# plt.ylabel('Y-axis')
# plt.show()

##-- multiple line plotting

# x=[1,2,3,4,5]
# y1=[10,12,5,8,7]
# y2=[8,10,3,6,5]
# plt.plot(x,y1,color='red')
# plt.plot(x,y2,color='green')
# plt.title('Line Plot')
# plt.xlabel('X-axis')
# plt.ylabel('Y-axis')
# plt.show()

# x=[1,2,3,4,5]
# y1=[10,12,5,8,7]
# y2=[8,10,3,6,5]
# plt.plot(x,y1,x,y2)
# plt.title('Line Plot')
# plt.xlabel('X-axis')
# plt.ylabel('Y-axis')
# plt.show()
##-- legend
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

####################################----- 2. Bar Chart -----####################################

# categories = ['A','B','C','D']
# values=[5,7,3,4]
# plt.bar(categories,values)
# plt.title('Bar Chart')
# plt.show()

####################################----- 3. Histogram -----####################################
"""
Difference Between Bar Graph and Histogram:
    Feature     	Bar Graph	                Histogram
    Type of data	Categorical (discrete)	    Numerical (continuous)
    Spaces          between bars Yes,           bars are separated	No, bars are touching
    X-axis	        Categories or labels	    Intervals or bins
    Y-axis	        Frequency or count	        Frequency or density
    Used for	    Comparing categories	    Showing distribution of continuous data

Simple Rule to Remember:
    "Bars have space, Histograms don’t."
    If the graph has spaces between columns, it’s likely a bar graph.
    If the graph has no space (bars touch), and the x-axis is numeric, it’s a histogram
"""
import numpy as np
# data=np.arange(10)
# plt.hist(data)
# plt.title('Histogram')
# plt.show()


# data=np.arange(10)
# plt.hist(data,bins=30)
# plt.title('Histogram')
# plt.show()

# data=np.random.randn(1000)
# plt.hist(data,)
# plt.title('Histogram')
# plt.show()

# data=np.random.randn(1000)
# plt.hist(data,bins=30)
# plt.title('Histogram')
# plt.show()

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

####################################----- 5. Pie Chart -----####################################
"""
autopct:
    The autopct parameter in a pie chart is used to display percentage values on the chart automatically.
    Common Formats for autopct
    Format	    What it shows   	Example Output
    '%1.1f%%'	1 decimal point	    22.5%
    '%1.0f%%'	No decimal      	23%
    '%1.2f%%'	2 decimal points	22.45%
"""

labels = ['Python', 'Java', 'C++', 'Ruby']
sizes = [40, 30, 20, 10]

plt.pie(sizes, labels=labels, autopct='%1.1f%%')
plt.title("Pie Chart")
plt.show()
