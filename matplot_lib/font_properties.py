"""
Common Font Properties
    Property	Description             	Example Value
    family	    Font family         	'serif', 'sans-serif', 'monospace'
    style	    Font style          	'normal', 'italic', 'oblique'
    weight	    Font weight (thickness)	'normal', 'bold', 'light', 'heavy', 'ultrabold'
    size    	Font size	             10, 12, 'large', 'x-small'
    variant 	Font variant        	'normal', 'small-caps'
    stretch 	Font stretch        	'normal', 'condensed', 'expanded'

"""
from matplotlib import pyplot as plt
# x=[1,2,3,4,5]
# y=[6,7,8,9,10]
# plt.plot(x,y)
# plt.title('Straight line',fontsize=10,color='green',fontweight='bold',fontstyle='italic')
# plt.xlabel('X-axis')
# plt.ylabel('Y-axis')
# plt.show()

###--font weight
"""
font weight:
    The fontweight property controls the thickness (boldness) of text in titles, labels, legends, etc.

Common Font Weight Options
    You can use names or numeric values:

🅰️ Named weights:
    Value	            Description
    'ultralight'	    Very thin
    'light'         	Light font
    'normal'	        Regular thickness (default)
    'medium'	        Slightly bold
    'semibold'	        Between medium and bold
    'bold'	            Bold
    'heavy'	            Heavier than bold
    'black'	            Very heavy

🅱️ Numeric weights (like in CSS):
    Value	Equivalent Name
    100	    ultralight
    200	    light
    400	    normal
    600	    semibold
    700	    bold
    900	    black

"""

# x=[1,2,3,4,5]
# y=[6,7,8,9,10]
# plt.plot(x,y)
# plt.title('Straight line',fontweight='bold')
# plt.xlabel('X-axis')
# plt.ylabel('Y-axis')
# plt.show()


# x=[1,2,3,4,5]
# y=[6,7,8,9,10]
# plt.plot(x,y)
# plt.title('Straight line',fontweight='ultralight')
# plt.xlabel('X-axis')
# plt.ylabel('Y-axis')
# plt.show()

# x=[1,2,3,4,5]
# y=[6,7,8,9,10]
# plt.plot(x,y)
# plt.title('Straight line',fontweight='ultralight')
# plt.xlabel('X-axis',fontweight='heavy')
# plt.ylabel('Y-axis',fontweight=300)
# plt.show()
#
# x=[1,2,3,4,5]
# y=[6,7,8,9,10]
# plt.plot(x,y)
# plt.title('Straight line',fontweight=900)
# plt.xlabel('X-axis')
# plt.ylabel('Y-axis')
# plt.show()

###--font style
"""
fontstyle:
    The fontstyle property controls the slant or tilt of the text (like italics).

Available fontstyle values
    Value   	Description
    'normal'	Standard upright text
    'italic'	Slanted text (if font supports it)
    'oblique'	Artificially slanted (less support)
Note:
    Not all fonts support 'italic' or 'oblique'. If unsupported, the style may default to 'normal'.
"""
# x=[1,2,3,4,5]
# y=[6,7,8,9,10]
# plt.plot(x,y)
# plt.title('Straight line',fontstyle='italic')
# plt.xlabel('X-axis')
# plt.ylabel('Y-axis')
# plt.show()

# x=[1,2,3,4,5]
# y=[6,7,8,9,10]
# plt.plot(x,y)
# plt.title('Straight line',fontstyle='oblique')
# plt.xlabel('X-axis',fontstyle='normal')
# plt.ylabel('Y-axis',fontstyle='italic')
# plt.show()

###--font size

"""
Predefined size strings (like CSS keywords):
    Value	        Approx. Size (pt)
    'xx-small'	        ~6
    'x-small'	        ~8
    'small'	            ~10
    'medium'	        ~12 (default)
    'large'	            ~14
    'x-large'	        ~16
    'xx-large'	        ~18+
"""

# x=[1,2,3,4,5]
# y=[6,7,8,9,10]
# plt.plot(x,y)
# plt.title('Straight line',fontsize=10)
# plt.xlabel('X-axis')
# plt.ylabel('Y-axis')
# plt.show()

# x=[1,2,3,4,5]
# y=[6,7,8,9,10]
# plt.plot(x,y)
# plt.title('Straight line',fontsize=20)
# plt.xlabel('X-axis')
# plt.ylabel('Y-axis')
# plt.show()
#
# x=[1,2,3,4,5]
# y=[6,7,8,9,10]
# plt.plot(x,y)
# plt.title('Straight line',fontsize='large')
# plt.xlabel('X-axis',fontsize=10)
# plt.ylabel('Y-axis',fontsize='x-large')
# plt.show()

###--- family

"""
Common Font Families in matplotlib
    You can pass either a generic family or a specific font name:

1. Generic families (platform-independent):
    Family	        Description
    'serif'	        Fonts with strokes (e.g., Times)
    'sans-serif'	Clean fonts (e.g., Arial)
    'monospace'	    All letters same width (e.g., Courier)
    'cursive'	    Handwriting-like fonts
    'fantasy'	    Decorative fonts
2. Specific font names (system-dependent):
        You can specify actual font names installed on your machine:
            'Arial'
            'Times New Roman'
            'Courier New'
            'Comic Sans MS'
            'Georgia'
            'Calibri'
            'DejaVu Sans'  # Default in matplotlib    
Difference Between Serif and Sans-Serif Fonts
    Feature	            Serif                                                               	Sans-Serif
    Definition	     Fonts with small decorative lines (serifs) at the ends of characters	Fonts with clean, simple lines and no serifs
    Appearance	     Classic, traditional, formal                                       	Modern, minimal, straightforward
    Best Used For	 Printed books, newspapers	                                            Web content, screens, presentations
    Readability    	 Better for long paragraphs in print                                	Better for on-screen reading
    Examples    	 Times New Roman, Georgia, Garamond	                                    Arial, Helvetica, Calibri, Verdana
"""

#
# x=[1,2,3,4,5]
# y=[6,7,8,9,10]
# plt.plot(x,y)
# plt.title('Straight line',family='serif')
# plt.xlabel('Straight line',family='sans-serif')
# plt.ylabel('Y-axis',family='monospace')
# plt.show()


# x=[1,2,3,4,5]
# y=[6,7,8,9,10]
# plt.plot(x,y)
# plt.title('Straight line',family='serif')
# plt.xlabel('Straight line',family='monospace')
# plt.ylabel('Straight line',family='sans-serif')
# plt.show()

##################################----- Using in font dict -----##################################


# font_title = {'family': 'serif', 'color': 'darkblue', 'weight': 'bold', 'size': 18}
# font_label = {'family': 'sans-serif', 'color': 'darkred', 'weight': 'normal', 'size': 14}
#
# plt.plot([1, 2, 3], [4, 5, 6])
# plt.title("Main Title", fontdict=font_title)
# plt.xlabel("X-Axis Label", fontdict=font_label)
# plt.ylabel("Y-Axis Label", fontdict=font_label)
# plt.show()

##################################----- Using Direct Keyword Arguments -----##################################
# x=[1,2,3,4,5]
# y=[6,7,8,9,10]
# plt.plot(x,y)
# plt.title("Main Title", fontsize=18, fontweight='bold', color='darkblue', family='serif')
# plt.xlabel("X-Axis", fontsize=14, fontstyle='italic', color='darkred')
# plt.ylabel("Y-Axis", fontsize=14, fontstyle='italic', color='darkred')
# plt.show()
