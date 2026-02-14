
import matplotlib.pyplot as plt
##############################----- 1. plt.subplot() (Basic Method) -----##############################

# x=[1,2,3,4,5]
# y1=[10,12,5,8,7]
# y2=[8,10,3,6,5]
# plt.plot(x,y1,x,y2)
# plt.show()

# x=[1,2,3,4,5]
# y1=[10,12,5,8,7]
# y2=[8,10,3,6,5]
# plt.plot(x,y1)
# plt.plot(x,y2)
# plt.show()

# x=[1,2,3,4,5]
# y1=[10,12,5,8,7]
# y2=[8,10,3,6,5]
# plt.subplot(1,2,1)
# plt.plot(x,y1)
# plt.subplot(1,2,2)
# plt.plot(x,y2)
# plt.show()

# # 1 row, 2 columns, 1st plot
# plt.subplot(1, 2, 1)
# plt.plot([1, 2, 3], [4, 5, 6],marker='o')
# plt.title("Plot 1")
# # 1 row, 2 columns, 2nd plot
# plt.subplot(1, 2, 2)
# plt.plot([1, 2, 3], [6, 5, 4],marker='o')
# plt.title("Plot 2")
# plt.tight_layout()
# plt.show()

## 1 row, 2 columns, 1st plot
# plt.suptitle('figure')
# plt.subplot(1, 2, 1)
# plt.plot([1, 2, 3], [4, 5, 6],marker='o')
# plt.title("Plot 1")
# # 1 row, 2 columns, 2nd plot
# plt.subplot(1, 2, 1)
# plt.plot([1, 2, 3], [6, 5, 4],marker='o')
# plt.title("Plot 2")
# plt.tight_layout()
# plt.show()

# plt.suptitle('figure',fontsize=10,fontweight='bold',fontstyle='italic',color='red')
# plt.subplot(1, 2, 1)
# plt.plot([1, 2, 3], [4, 5, 6],marker='o')
# plt.title("Plot 1")
# # 1 row, 2 columns, 2nd plot
# plt.subplot(1, 2, 1)
# plt.plot([1, 2, 3], [6, 5, 4],marker='o')
# plt.title("Plot 2")
# plt.tight_layout()
# plt.show()


##############################----- 2. plt.subplots() (Recommended Way) -----##############################

# fig, axs = plt.subplots(2, 2)  # 2x2 grid
# plt.show()

#
# plt.suptitle('figure')
# fig, axs = plt.subplots(2, 2)  # 2x2 grid
#
# axs[0, 0].plot([1, 2, 3], [4, 5, 6])
# axs[0, 0].set_title("Top Left")
#
# axs[0, 1].bar([1, 2, 3], [3, 2, 1])
# axs[0, 1].set_title("Top Right")
#
# axs[1, 0].scatter([1, 2, 3], [6, 5, 4])
# axs[1, 0].set_title("Bottom Left")
#
# axs[1, 1].hist([1, 1, 2, 3, 3, 3])
# axs[1, 1].set_title("Bottom Right")
#
# plt.tight_layout()
# plt.show()



# fig, axs = plt.subplots(1, 2)  # 1 row, 2 columns
#
# # First subplot
# axs[0].plot([1, 2, 3], [4, 5, 6])
# axs[0].set_title("Plot 1")
# axs[0].set_xlabel("X Axis 1")
# axs[0].set_ylabel("Y Axis 1")
#
# # Second subplot
# axs[1].plot([1, 2, 3], [6, 5, 4])
# axs[1].set_title("Plot 2")
# axs[1].set_xlabel("X Axis 2")
# axs[1].set_ylabel("Y Axis 2")
#
# plt.tight_layout()
# plt.show()

# plt.suptitle('figure',fontsize=20,fontweight='bold',fontstyle='italic',color='red')
# fig, axs = plt.subplots(2, 2)  # 2x2 grid
#
# axs[0, 0].plot([1, 2, 3], [4, 5, 6])
# axs[0, 0].set_title("Top Left",fontsize=10,fontweight='heavy',fontstyle='oblique',color='green')
#
# axs[0, 1].bar([1, 2, 3], [3, 2, 1])
# axs[0, 1].set_title("Top Right",fontsize=10,fontweight='heavy',fontstyle='oblique',color='red')
#
# axs[1, 0].scatter([1, 2, 3], [6, 5, 4])
# axs[1, 0].set_title("Bottom Left",fontsize=10,fontweight='heavy',fontstyle='oblique',color='y')
#
# axs[1, 1].hist([1, 1, 2, 3, 3, 3])
# axs[1, 1].set_title("Bottom Right",fontsize=10,fontweight='heavy',fontstyle='oblique',color='k')
#
# plt.tight_layout()
# plt.show()

###--- using a loop
# fig, axs = plt.subplots(2, 1)  # 2 rows, 1 column
# for i in range(2):
#     axs[i].plot([1, 2, 3], [3*i + 1, 2*i + 2, i + 3])
#     axs[i].set_xlabel(f"X label {i+1}")
#     axs[i].set_ylabel(f"Y label {i+1}")
#     axs[i].set_title(f"Subplot {i+1}")
#
# plt.tight_layout()
# plt.show()

"""
suptitle:
    used to give title to figure
    it is possible for subplot not for subplots
    if you try to create suptitle for subplots then a new page is open for only suptitle
"""
# ###########################---- multiple plots ----########################
# l=["r","g","b","y","r"]
# for i in range(5):
#     plt.plot([i+1,i+2],[i-1,i-2],color=l[i])
#     plt.title(f"{i} th loop")
#     plt.show()


# l=["r","g","b","y","r"]
# for i in range(5):
#     plt.plot([i+1,i+2],[i-1,i-2],color=l[i])
#     plt.title(f"{i} th loop")
#     plt.tight_layout()
#     plt.show()


# l=["r","g","b","y","r"]
# for i in range(5):
#     plt.plot([i+1,i+2],[i-1,i-2],color=l[i])
#     plt.title(f"{i} th loop")
#     plt.tight_layout()
# plt.show()


