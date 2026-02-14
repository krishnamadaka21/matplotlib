import matplotlib.pyplot as plt

# plt.plot([1,2,3], [4,5,6])
# plt.show()

# plt.figure(figsize=(150,4))
# plt.plot([1,2,3], [4,5,6])
# plt.show()

# plt.figure(figsize=(5,4), dpi=200)
# plt.plot([1,2,3], [4,5,6])
# plt.show()

"""
figure(figsize=(5,4))
    means you are creating a new figure (the "canvas" where plots will be drawn) with a specified size.
    figsize=(5,4) sets the width and height of the figure in inches.
    5 → width = 5 inches
    4 → height = 4 inches
    So the total size of your plotting area will be 5 inches wide and 4 inches tall.

⚖️ Note:

    The actual display size in pixels also depends on the DPI (dots per inch) setting of the figure.
    For example, if dpi=100, then the figure will be 5*100 = 500 pixels wide and 4*100 = 400 pixels tall.
"""
# import matplotlib.pyplot as plt
#
# plt.figure(figsize=(5,4), dpi=100)
# plt.plot([1,2,3], [4,5,6])
# plt.show()
# This makes a plot with dimensions 500×400 pixels.
