import matplotlib.pyplot as plt
"""
Parameters You Should Know:
    Parameter	    Meaning/Use
    labels      	Names of categories
    sizes       	Values for each category
    autopct	        Format for percentage values (e.g. %1.1f%%)
    startangle  	Rotation of the pie chart
    shadow      	Adds shadow effect
    colors      	You can specify custom colors (optional)
    explode     	Offset slices for emphasis (e.g., (0.1, 0, 0, 0))
"""

labels = ['Python', 'Java', 'C++', 'Ruby']
sizes = [40, 30, 20, 10]

###################--- sizes
# plt.pie(sizes)
# plt.title("Pie Chart")
# plt.show()
###################--- labels
# plt.pie(sizes,labels=labels)
# plt.title("Pie Chart")
# plt.show()
###################--- autopct
"""
autopct:
    The autopct parameter in a pie chart is used to display percentage values on the chart automatically.
    Common Formats for autopct
    Format	    What it shows   	Example Output
    '%1.1f%%'	1 decimal point	    22.5%
    '%1.0f%%'	No decimal      	23%
    '%1.2f%%'	2 decimal points	22.45%
"""

# plt.pie(sizes, labels=labels, autopct='%1.1f%%')
# plt.title("Pie Chart")
# plt.show()

###################--- startangle

# plt.pie(sizes, labels=labels, autopct='%1.1f%%',startangle=90)
# plt.title("Pie Chart")
# plt.show()

# plt.subplot(1,2,1)
# plt.pie(sizes, labels=labels, autopct='%1.1f%%')
# plt.title("Pie Chart")
#
# plt.subplot(1,2,2)
# plt.pie(sizes, labels=labels, autopct='%1.1f%%',startangle=180)
# plt.title("Pie Chart")
# plt.show()

###################--- shadow
# plt.pie(sizes, labels=labels, autopct='%1.1f%%',startangle=180,shadow=True)
# plt.title("Pie Chart")
# plt.show()


###################--- colors
# c=['red','green','blue','orange']
# plt.pie(sizes, labels=labels, autopct='%1.1f%%',startangle=180,colors=c)
# plt.title("Pie Chart")
# plt.legend()
# plt.show()

# c=['red','green','blue','orange']
# plt.figure(figsize=(6,10)) #it can increase the size of result page
# plt.pie(sizes, labels=labels, autopct='%1.1f%%',startangle=180,colors=c)
# plt.title("Pie Chart")
# plt.legend()
# plt.show()


###################--- explodes
"""
explode:
    The explode parameter is used to "pull out" slices of the pie chart — like you're exploding one part out for emphasis.
Why Use explode?
    To highlight or emphasize one or more specific sections of the pie chart (e.g., the largest class, a special category, or an anomaly).
Syntax
    explode = (0.1, 0, 0, 0)  # Only the 1st slice is pulled out    
    plt.pie(sizes, labels=labels, explode=explode)
    It takes a tuple/list of floats, one for each slice
    0 = no explosion
    >0 = slice will move outward (e.g., 0.1 means move 10% away from the center)
"""
# explodes=(0.1,0,0,0)
# plt.pie(sizes, labels=labels, autopct='%1.1f%%',startangle=180,explode=explodes)
# plt.title("Pie Chart")
# plt.show()

# explodes=(1,0,0,0)
# plt.pie(sizes, labels=labels, autopct='%1.1f%%',startangle=180,explode=explodes)
# plt.title("Pie Chart")
# plt.show()