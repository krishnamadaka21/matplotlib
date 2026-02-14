import matplotlib.pyplot as plt

# Example exam scores
# scores = [45, 47, 48, 55, 59, 61, 63, 64, 70, 72]
# plt.boxplot(scores)
# plt.title("Exam Scores - Boxplot")
# plt.ylabel("Scores")
# plt.show()

# data = [7, 8, 8, 9, 10, 10, 11, 12, 13, 50]
# plt.boxplot(data)
# plt.title("Boxplot with Outlier")
# plt.show()

# data = [2,14,15,16,17,18,19,50]
# plt.boxplot(data)
# plt.title("Boxplot with Outlier")
# plt.show()


# data = [7, 8, 8, 9, 10, 10, 11, 12, 13, 50]
# plt.boxplot(data)
# plt.title("Boxplot with Outlier")
# plt.show()
"""
🔹 What is a Boxplot?

    A boxplot (or whisker plot) is used to show the distribution of data based on five summary statistics:
    
    Minimum (excluding outliers)
    Q1 (25th percentile)
    Median (Q2) (50th percentile)
    Q3 (75th percentile)
    Maximum (excluding outliers)

    👉 Outliers are shown as individual points.

🔹 How it Works

    Sort the data.
    Compute:
        Q1 (25th percentile)
        Q2 (Median, 50th percentile)
        Q3 (75th percentile)
    Compute IQR = Q3 − Q1
    Whiskers are drawn up to:
        Lower whisker = Q1 − 1.5×IQR
        Upper whisker = Q3 + 1.5×IQR
        Any points outside = outliers.
        
👉 Output:
    Box = between Q1 and Q3
    Orange line = median (Q2)
    Whiskers = min & max within range
    Circles = outliers (like 50 here)        
"""
"""
🔹 Step 1: Sort
[7, 8, 8, 9, 10, 10, 11, 12, 13, 50]

🔹 Step 2: Median (Q2)
n = 10 → median = avg of 5th & 6th = (10 + 10) / 2 = 10
So, Q2 = 10

🔹 Step 3: Q1 and Q3
Lower half = [7, 8, 8, 9, 10] → Q1 = 8
Upper half = [10, 11, 12, 13, 50] → Q3 = 12

🔹 Step 4: IQR
IQR = Q3 − Q1 = 12 − 8 = 4

🔹 Step 5: Whisker limits
Lower whisker = Q1 − 1.5 × IQR = 8 − 6 = 2
   → min ≥ 2 is 7
Upper whisker = Q3 + 1.5 × IQR = 12 + 6 = 18
   → max ≤ 18 is 13

🔹 Step 6: Outliers
Values beyond whiskers:
   Above 18 → 50 is an outlier
   Below 2 → none

"""

############--- notch
"""
1. notch

    notch=True → makes a notched boxplot.
    The notch shows a confidence interval (CI) around the median.
    Useful for comparing medians of multiple groups.
"""
# data = [2,14,15,16,17,18,19,50]
# plt.boxplot(data)
# plt.title("Boxplot with Outlier")
# plt.show()
#
# data = [2,14,15,16,17,18,19,50]
# plt.boxplot(data,notch=True)
# plt.title("Boxplot with Outlier")
# plt.show()

############--- vert
"""
2. vert

    vert=True → vertical boxplot (default).
    vert=False → horizontal boxplot.
    Helps when comparing many features (horizontal often cleaner).
"""
# data = [2,14,15,16,17,18,19,50]
# plt.boxplot(data)
# plt.title("Boxplot with Outlier")
# plt.show()
#
# data = [2,14,15,16,17,18,19,50]
# plt.boxplot(data,vert=True)
# plt.title("Boxplot with Outlier")
# plt.show()
#
# data = [2,14,15,16,17,18,19,50]
# plt.boxplot(data,vert=False)
# plt.title("Boxplot with Outlier")
# plt.show()

############--- patch_artist
"""
3. patch_artist

    patch_artist=True → fills the box with color.
    By default (False), the box is just outlines.
    Useful for visualization when presenting results.
"""
# data = [2,14,15,16,17,18,19,50]
# plt.boxplot(data)
# plt.title("Boxplot with Outlier")
# plt.show()
#
# data = [2,14,15,16,17,18,19,50]
# plt.boxplot(data,patch_artist=True)
# plt.title("Boxplot with Outlier")
# plt.show()
############--- labels/tick_labels

# data = [2,14,15,16,17,18,19,50]
# plt.boxplot(data)
# plt.title("Boxplot with Outlier")
# plt.show()

# data = [2,14,15,16,17,18,19,50]
# plt.boxplot(data,labels=["Group A"])
# plt.title("Boxplot with Outlier")
# plt.show()

# data = [2,14,15,16,17,18,19,50]
# plt.boxplot(data,tick_labels=["Group A"])
# plt.title("Boxplot with Outlier")
# plt.show()

# Two datasets
# data1 = [7, 8, 8, 9, 10, 10, 11, 12, 13, 50]   # has an outlier (50)
# data2 = [15, 16, 17, 18, 19, 20, 21, 22, 40]  # has an outlier (40)
#
# # Boxplot with labels
# plt.boxplot([data1, data2],
#             labels=["Group A", "Group B"],   # custom labels
#             notch=True,                      # notched for CI around median
#             patch_artist=True,               # filled boxes
#             showmeans=True,                  # show mean
#             boxprops=dict(facecolor="lightblue"),
#             medianprops=dict(color="red", linewidth=2),
#             flierprops=dict(marker="o", markerfacecolor="orange"))
#
# plt.title("Comparison of Group A vs Group B")
# plt.ylabel("Values")
# plt.show()
"""
🔹 What you’ll see:
    Two side-by-side boxplots, one for Group A and one for Group B.
    Each box:
        Blue fill (patch_artist=True).
        Red line for median.
        Green triangle (mean).
        Orange circles (outliers).
    Notch around the median = confidence interval.
"""

############--- showmeans
"""
5. showmeans

    showmeans=True → draws a symbol (often a green triangle) for the mean.
    Important in FAANG interviews: median ≠ mean, and comparing both gives insights.
"""
# data = [2,14,15,16,17,18,19,50]
# plt.boxplot(data)
# plt.title("Boxplot with Outlier")
# plt.show()
#
# data = [2,14,15,16,17,18,19,50]
# plt.boxplot(data,showmeans=True)
# plt.title("Boxplot with Outlier")
# plt.show()


############--- whis
"""
Controls whisker length:

    Default whis=1.5 → whiskers extend to Q1−1.5×IQR and Q3+1.5×IQR.
    Can set a different multiplier, e.g., whis=2.0.
    Or pass percentiles, e.g., whis=[5,95] → whiskers extend to 5th and 95th percentiles.
"""
# data = [2,14,15,16,17,18,19,50]
# plt.boxplot(data)
# plt.title("Boxplot with Outlier")
# plt.show()
#
# data = [2,14,15,16,17,18,19,50]
# plt.boxplot(data,whis=35)
# plt.title("Boxplot with Outlier")
# plt.show()

############---  flierprops / boxprops / whiskerprops / capprops / medianprops
"""
7. flierprops / boxprops / whiskerprops / capprops / medianprops

    Styling options to customize appearance:
    flierprops → style of outliers
    boxprops → box style
    medianprops → line style for median
    whiskerprops, capprops → whiskers & caps style
"""

# data = [2,14,15,16,17,18,19,50]
# plt.boxplot(data,
#             patch_artist=True,
#             boxprops=dict(facecolor="green"),
#             medianprops=dict(color="red", linewidth=2),
#             flierprops=dict(marker="o", markerfacecolor="orange"))
# plt.title("Boxplot with Outlier")
# plt.show()
#
# data = [2,14,15,16,17,18,19,50]
# plt.boxplot(data,
#             boxprops=dict(facecolor="lightblue"),
#             medianprops=dict(color="red", linewidth=2),
#             flierprops=dict(marker="o", markerfacecolor="orange"))
# plt.title("Boxplot with Outlier")
# plt.show()


"""
✅ Summary for FAANG-level:
    Be fluent with:
        notch, vert, patch_artist, labels, showmeans, whis
        Styling (flierprops, boxprops, medianprops)
        And always know the math behind boxplots (Q1, Q2, Q3, IQR, whiskers, outliers).
"""