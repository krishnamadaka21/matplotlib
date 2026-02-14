from matplotlib import pyplot as plt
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
"""
Important Parameters
Parameter	Description
data	The input numeric values (can be a NumPy array)
bins	Number of intervals (default: auto)
color	Fill color of bars
edgecolor	Color of bar edges
histtype	Type of histogram ('bar', 'step', 'stepfilled')
density=True	Normalize the histogram (area = 1)
"""
# l=[1,2,3,1,2,3,1,2,4,5,5,2,4,1,3,1]
# c=[1,2,3,4,5]
# plt.hist(l)
# plt.show()
#
# l=[1,2,3,1,2,3,1,2,4,5,5,2,4,1,3,1,9]
# c=[1,2,3,4,5,9]
# plt.hist(l,edgecolor='r')
# plt.xticks(c)
# plt.show()



# l=[1,2,3,1,2,3,1,2,4,5,5,2,4,1,3,1,9]
# c=[1,2,3,4,5,9]
# plt.hist(l,color='r')
# plt.xticks(c)
# plt.show()


"""
What Does bins Mean in a Histogram?
    In a histogram, bins are the intervals (or "buckets") into which your data values are grouped. 
    The histogram counts how many values fall into each bin and draws a bar for it.

Think of Bins Like:
    If you have exam scores:
            [45, 47, 48, 55, 59, 61, 63, 64, 70, 72]
            With bins=5, the histogram might group them like:
                    40  –50.4
                    50.4–55.8
                    55.8–61.2
                    61.2–66.6
                    66.6–72
                    
                    because difference=max-min/bins
                    Here:
                        (72-45)/5=5.4
            Each bin will show how many values fall within its range.
"""
# data= [45, 47, 48, 55, 59, 61, 63, 64, 70, 72]
# plt.hist(data,bins=5,edgecolor='k')
# plt.show()

# data= [45, 47, 48, 55, 59, 61, 63, 64, 70, 72]
# plt.hist(data,bins=10,edgecolor='k')
# plt.show()

# data= [45, 47, 48, 55, 59, 61, 63, 64, 70, 72]
# plt.hist(data,edgecolor='r')
# plt.show()

"""
Note:
    if bins did'nt given anything can be possible
    (bins="auto", bins="sturges", bins="fd", and bins=len(arr)) 
"""