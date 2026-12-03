import matplotlib.pyplot as plt
import numpy as np

# scatter plot = Used to tell the relationship between two variables
#                tells the correlation btw variables (+, -, none)

x1 = np.array([0, 1, 3, 4, 5, 6, 6])
y1 = np.array([34, 43 ,49, 54, 65, 76 , 97])

x2 = np.array([0, 1, 4, 6, 7, 8, 9])
y2 = np.array([21, 34, 58, 65, 73, 87, 92])

plt.scatter(x1, y1, label="1st Set",
                     color="red",
                     marker="x",
                     s=100)

plt.scatter(x2, y2, label="2nd Set",
                     color="Blue",
                     marker="*",
                     s=100)

plt.title("Scatter plot")
plt.xlabel("X_axis")
plt.ylabel("Y_axis")

plt.legend()
plt.show()
