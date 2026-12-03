import matplotlib.pyplot as plt
import numpy as np

# histogram = It is a visual representation of the distributiion of a quantitative data.
#             the data is displayed in bins(intervals)

scores = np.random.normal(loc = 60, scale = 20, size = 89)
scores = np.clip(scores, 0, 100)

plt.hist(scores, bins = 10,
                 color="lightgreen",
                 edgecolor="Black")

plt.title("Exam scores")
plt.xlabel("Scores")
plt.ylabel("Number of students")


plt.show()
