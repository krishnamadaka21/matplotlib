import matplotlib.pyplot as plt

# plt.plot([0, 1, 2], [0, 1, 4])   # simple line plot
# plt.scatter([0, 1, 2], [0, 1, 4])
# plt.text(1, 2, "Here!", color="red", fontsize=12)  # add text at (x=1, y=2)
# plt.show()
"""
plt.text(x, y, s, **kwargs)
    is used to add text at a specific location on your plot.
    x, y → coordinates where the text will be placed (in data coordinates by default).
    s → the string (text) you want to display.
    **kwargs → optional styling arguments (like color, fontsize, rotation, alignment, etc.).
    
    Common options for plt.text:
        fontsize=12 → sets font size.
        color="blue" → sets text color.
        rotation=45 → rotates the text.
        ha="center" / va="bottom" → horizontal/vertical alignment.

        ha stands for horizontal alignment of the text relative to the (x, y) point you place it at.
        Options for ha:
            "left" → text is aligned so that the left edge starts at (x, y)
            "center" → text is centered on (x, y)
            "right" → text is aligned so that the right edge ends at (x, y)
            
        va stands for vertical alignment of the text relative to the (x, y) position.
        Options for va:
            "top" → the top of the text is placed at (x, y)
            "center" → the text is centered vertically on (x, y)
            "bottom" → the bottom of the text is placed at (x, y)
            "baseline" → aligns the text baseline (default, where letters like “a, b, c” sit) to (x, y)    
"""
#####-- ha
# plt.scatter(1,1,color="r")
# plt.text(1, 1, "Left", ha="left", color="red")
# plt.text(1, 1, "Center", ha="center", color="green")
# plt.text(1, 1, "Right", ha="right", color="blue")
#
# plt.show()

#####-- va

# plt.scatter(1,1,color="r")
# plt.text(1, 1, "Top", va="top", color="red")
# plt.text(1, 1, "Center", va="center", color="green")
# plt.text(1, 1, "Bottom", va="bottom", color="blue")
# plt.text(1, 1, "Baseline", va="baseline", color="purple")
# plt.show()

#####-- va & ha
# plt.scatter(1,1,color="r")
# plt.text(1, 2, "Hello", ha="center", va="bottom")
# plt.show()



