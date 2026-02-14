"""
Basic Syntax
    matplotlib.pyplot.imshow(X, cmap=None, interpolation=None)
    X → The 2D array or image data (e.g., NumPy array).
    cmap → Colormap (for non-RGB data, e.g., 'gray', 'viridis', 'plasma').
    interpolation → Controls how pixel values are interpolated ('nearest', 'bilinear', 'bicubic', etc.).
"""
# import matplotlib.pyplot as plt
# import numpy as np

# data = [[1,2,3,4,5],[7,8,9,10,8]]  # 5x5 random matrix
# plt.imshow(data, cmap='plasma', interpolation='bicubic')
# plt.colorbar()  # add color scale
# plt.title("Heatmap using imshow")
# plt.show()

"""
In an image represented as a matrix/array:

    Each entry A[i][j] corresponds to one pixel.
    i → row index (vertical position, y-axis).
    j → column index (horizontal position, x-axis).

    If it’s a 2D matrix (grayscale image):
        A = [
            [A11, A12, A13],
            [A21, A22, A23],
            [A31, A32, A33]
            ]

    Each A[i][j] is one pixel’s intensity (e.g., 0–255 for grayscale).
    Example: A[2][3] = pixel in row 2, column 3.

If it’s a 3D matrix (RGB image):
    A[i][j] = [R, G, B]
    Now each pixel is a list of three values.
    Example:
        A[2][3] = [255, 0, 0] → Red pixel
        A[4][5] = [0, 255, 0] → Green pixel

Summary

    2D array → one number per pixel (grayscale).
    3D array → three numbers per pixel (color).
    Always: A[i][j] = Pixel at (row i, column j).
    
Example 1: Each Aij   is an integer (grayscale image)
    Here the matrix is 2D. Every element is just one number = pixel intensity.    
    # 3x3 grayscale image (each Aij is an integer)
    A = np.array([
        [0, 128, 255],   # Row 0
        [60, 180, 200],  # Row 1
        [30, 90, 150]    # Row 2
        ], dtype=np.uint8)
    👉 Each number (0–255) = one pixel’s brightness (0=black, 255=white).

Example 2: Each Aij is a list (RGB color image)
    Here the matrix is 3D. Each element is a list [R,G,B].
    # 2x3 color image (each Aij is a list of 3 values)
    B = np.array([
        [[255, 0, 0],   [0, 255, 0],   [0, 0, 255]],   # Row 0: Red, Green, Blue
        [[255, 255, 0], [0, 255, 255], [255, 0, 255]]  # Row 1: Yellow, Cyan, Magenta
        ], dtype=np.uint8)
    👉 Each pixel = a list of 3 integers [R, G, B].
"""
import matplotlib.pyplot as plt
import numpy as np

# 3x3 grayscale image (each Aij is an integer)
# A = np.array([
#     [0, 128, 255],   # Row 0
#     [60, 180, 200],  # Row 1
#     [30, 90, 150]    # Row 2
# ], dtype=np.uint8)
#
# plt.imshow(A, cmap="gray", interpolation="nearest")
# plt.colorbar()
# plt.title("Grayscale: Aij is an integer")
# plt.show()


# 2x3 color image (each Aij is a list of 3 values)
# B = np.array([
#     [[255, 0, 0],   [0, 255, 0],   [0, 0, 255]],   # Row 0: Red, Green, Blue
#     [[255, 255, 0], [0, 255, 255], [255, 0, 255]]  # Row 1: Yellow, Cyan, Magenta
# ], dtype=np.uint8)
#
# plt.imshow(B, interpolation="nearest")
# plt.title("Color: Aij is a list [R,G,B]")
# plt.show()

"""
✅ So in words:

    Case 1: Aij = integer → grayscale pixel.
    Case 2: Aij = [R,G,B] list → color pixel.
"""
