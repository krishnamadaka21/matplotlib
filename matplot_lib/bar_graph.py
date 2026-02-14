from matplotlib import pyplot as plt

#############################################----- bar -----#############################################
##-- vertical bar graph
# x=['A','B','C','D','E']
# y=[5,2,7,2,9]
# plt.bar(x,y)
# plt.title('vertical bar graph')
# plt.show()

# x=['A','B','C','D','E']
# y=[5,2,7,2,9]
# plt.bar(y,x)
# plt.title('vertical bar graph')
# plt.show()
#
##-- horizontal bar graph
# x=['A','B','C','D','E']
# y=[5,2,7,2,9]
# plt.barh(x,y)
# plt.title('horizontal bar graph')
# plt.show()

"""
Useful Parameters:
    Parameter	Meaning	Example
    color       	Bar fill color	color='red'
    edgecolor	    Color of bar borders	edgecolor='black'
    width	        Width of bars (for vertical)	width=0.5
    height	        Height of bars (for horizontal)	height=0.3
    align	        'center' or 'edge'	align='center'
    label	        Label for legend	label='Group 1'
    bottom          it can fix the bar starting point (or)Controls where the next bar starts.It stacks the second bar on top of the first
"""

##-- color
# x=['A','B','C','D','E']
# y=[5,2,7,2,9]
# plt.bar(x,y,color='red')
# plt.title('horizontal bar graph')
# plt.show()

##-- edgecolor
# x=['A','B','C','D','E']
# y=[5,2,7,2,9]
# plt.bar(x,y,color='red',edgecolor='k')
# plt.title('horizontal bar graph')
# plt.show()

##-- facecolor
# x=['A','B','C','D','E']
# y=[5,2,7,2,9]
# plt.bar(x,y,color='red',edgecolor='k',facecolor='g')
# plt.title('horizontal bar graph')
# plt.show()

##-- width
# x=['A','B','C','D','E']
# y=[5,2,7,2,9]
# plt.bar(x,y,color='red',width=0.5)
# plt.title('horizontal bar graph')
# plt.show()

##-- height
# x=['A','B','C','D','E']
# y=[5,2,7,2,9]
# plt.barh(x,y,color='red',height=0.8)
# plt.title('horizontal bar graph')
# plt.show()

##-- align
# # align: Literal["center", "edge"] = "center",
# x=['A','B','C','D','E']
# y=[5,2,7,2,9]
# plt.bar(x,y,color='red',align='edge')
# plt.title('horizontal bar graph')
# plt.show()

##-- bottom and left

# x=['A','B','C','D','E']
# y=[5,2,7,2,9]
# plt.bar(x,y,color='red',align='edge',bottom=2)
# plt.title('horizontal bar graph')
# plt.xlabel('X-axis')
# plt.ylabel('Y-axis')
# plt.show()

# x=['A','B','C','D','E']
# y=[5,2,7,2,9]
# plt.barh(x,y,color='red',align='edge',left=2)
# plt.title('horizontal bar graph')
# plt.xlabel('X-axis')
# plt.ylabel('Y-axis')
# plt.show()

# x=['A','B','C','D','E']
# y=[5,2,7,2,9]
# plt.bar(x,y,color='red',align='edge',bottom=[3,2,1,4,0])
# plt.title('horizontal bar graph')
# plt.show()

##-- label
# x=['A','B','C','D','E']
# y=[5,2,7,2,9]
# y1=[5,9,2,5,6]
# plt.bar(x,y,color='red',width=0.3,label='B-1')
# plt.bar(x,y1,width=0.2,label='B-2')
# plt.title('horizontal bar graph')
# plt.legend()
# plt.show()

##-- different colors
# x=['A','B','C','D','E']
# y=[5,2,7,2,9]
# y1=[5,9,2,5,6]
# c=['red','green','blue','orange','yellow']
# plt.bar(x,y,color=c,width=0.3,label='B-1')
# plt.title('horizontal bar graph')
# plt.legend()
# plt.show()

#############################################----- stacked bar -----#############################################
"""
Definition:
    Stacked Bar Plot is a type of bar chart where multiple bars are stacked on top of each other (for vertical) or
    side by side horizontally (for horizontal) to represent part-to-whole relationships.
So in simple words:
    Concatenation of more bars one upon another is called a stacked bar plot.
Each segment of the bar represents a subcategory, and the full bar height or length shows the total.
"""

#####################---  Stacked Bar Plot – Vertical

# labels = ['A', 'B', 'C']
# group1 = [10, 20, 30]
# group2 = [5, 15, 10]
# group3 = [8, 3, 6]
# x = range(len(labels))
# group3_start=[group1[i]+group2[i] for i in range(len(labels))]
# plt.bar(x, group1, label='Group 1', color='skyblue')
# plt.bar(x, group2, bottom=group1, label='Group 2', color='red')
# plt.xticks(x, labels)
# plt.ylabel('Total')
# plt.title('Stacked Bar Plot')
# plt.legend()
# plt.show()

# labels = ['A', 'B', 'C']
# group1 = [10, 20, 30]
# group2 = [5, 15, 10]
# group3 = [8, 3, 6]
# x = range(len(labels))
# group3_start=[group1[i]+group2[i] for i in range(len(labels))]
# plt.bar(x, group1, label='Group 1', color='skyblue')
# plt.bar(x, group2, bottom=group1, label='Group 2', color='red')
# plt.bar(x, group3, bottom=group3_start, label='Group 3', color='green')
# plt.xticks(x, labels)
# plt.ylabel('Total')
# plt.title('Stacked Bar Plot')
# plt.legend()
# plt.show()

#####################---  Horizontal Stacked Bar

# labels = ['A', 'B', 'C']
# group1 = [10, 20, 30]
# group2 = [5, 15, 10]
#
# x = range(len(labels))
# plt.barh(x, group1, label='Group 1', color='skyblue')
# plt.barh(x, group2, left=group1, label='Group 2', color='lightgreen')
#
# plt.yticks(x, labels)
# plt.xlabel('Total')
# plt.title('Horizontal Stacked Bar Plot')
# plt.legend()
# plt.show()

# labels = ['A', 'B', 'C']
# group1 = [10, 20, 30]
# group2 = [5, 15, 10]
# group3 = [8, 3, 6]
# group4 = [2, 2, 3]
# x = range(len(labels))
# group3_start=[group1[i]+group2[i] for i in range(len(labels))]
# group4_start=[group3_start[i]+group3[i] for i in range(len(labels))]
# plt.barh(x, group1, label='Group 1', color='skyblue')
# plt.barh(x, group2, left=group1, label='Group 2', color='red')
# plt.barh(x, group3, left=group3_start, label='Group 3', color='green')
# plt.barh(x, group4, left=group4_start, label='Group 4', color='orange')
# plt.yticks(x, labels)
# plt.xlabel('Total')
# plt.title('Stacked Bar Plot')
# plt.legend()
# plt.show()

#############################################----- multiple bar(or) grouped bar -----#############################################
"""
Multiple bar:
    Multiple Bar Plots (also called Grouped Bar Plots) in Matplotlib.   
    These are used to compare different groups side by side for the same categories.

Definition:
    A multiple bar plot shows bars next to each other (not stacked) for each category, helping us compare values across groups.
 
Key Concepts:
    Element	        Description
    np.arange()	    Generates positions for bars
    width	        Controls how far apart the bars are
    x ± width/2	    Moves bars side by side instead of overlap

Difference vs. Stacked Bar:
    Feature	        Stacked Bar	                    Multiple Bar
    Appearance	    Bars on top of each other	    Bars side by side
    Use case	    Part-to-whole	                Group comparison
    Complexity	    Hard to read with many parts	Easy to compare between groups
"""
####################--- 1.Vertical Multiple Bar Plot
import numpy as np
# group1 = [10, 20, 15]
# group2 = [12, 18, 13]
#
# x = np.arange(len(group1))  # [0, 1, 2]
# width = 0.35  # width of each bar
#
# plt.bar(x - width/2, group1,width=width, label='Group 1', color='skyblue')
# plt.bar(x + width/2, group2,width=width, label='Group 2', color='orange')
#
# plt.title("Multiple Bar Plot")
# plt.xlabel("Category")
# plt.ylabel("Values")
# plt.legend()
# plt.show()

### placements comparision
# years=['2017','2018','2019','2020']
# cse=[74,82,89,79]
# it=[58,72,76,61]
# ece=[67,74,81,68]
# eee=[53,45,57,41]
# w=0.2
# cse_bar=np.arange(len(years))
# it_bar=[i+w for i in cse_bar]
# ece_bar=[i+w for i in it_bar]
# eee_bar=[i+w for i in ece_bar]
# plt.title('PLACEMENTS COMPARISON')
# plt.bar(cse_bar,cse,width=w,label='CSE',color='red')
# plt.bar(it_bar,it,width=w,label='IT',color='green')
# plt.bar(ece_bar,ece,width=w,label='ECE',color='blue')
# plt.bar(eee_bar,eee,width=w,label='EEE',color='orange')
# plt.legend()
# plt.xticks(cse_bar,years)
# plt.show()

####################--- 2.horizontal Multiple Bar Plot

# import numpy as np
# group1 = [10, 20, 15]
# group2 = [12, 18, 13]
#
# x = np.arange(len(group1))  # [0, 1, 2]
# width = 0.35  # width of each bar
# plt.barh(x - width/2, group1, height=width, label='Group 1', color='skyblue')
# plt.barh(x + width/2, group2, height=width, label='Group 2', color='orange')
#
# plt.title("Multiple Horizontal Bar Plot")
# plt.xlabel("Values")
# plt.ylabel("Category")
# plt.legend()
# plt.show()


### placements comparision
# years=['2017','2018','2019','2020']
# cse=[74,82,89,79]
# it=[58,72,76,61]
# ece=[67,74,81,68]
# eee=[53,45,57,41]
# w=0.2
# cse_bar=np.arange(len(years))
# it_bar=[i+w for i in cse_bar]
# ece_bar=[i+w for i in it_bar]
# eee_bar=[i+w for i in ece_bar]
# plt.title('PLACEMENTS COMPARISON')
# plt.barh(cse_bar,cse,height=w,label='CSE',color='red')
# plt.barh(it_bar,it,height=w,label='IT',color='green')
# plt.barh(ece_bar,ece,height=w,label='ECE',color='blue')
# plt.barh(eee_bar,eee,height=w,label='EEE',color='orange')
# plt.legend()
# plt.yticks(cse_bar,years)
# plt.show()