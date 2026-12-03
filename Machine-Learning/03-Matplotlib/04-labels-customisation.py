import matplotlib.pyplot as plt
import numpy as np

y1 = np.array([2000, 3000, 4000, 5000, 6000])

x1 = np.array([1, 2, 3, 4, 5])
x2 = np.array([6, 3, 5, 2, 2])
x3 = np.array([2, 5, 2, 3, 4])

plt.scatter(x1, y1, label="Product A", color = "green", marker = "o")
plt.scatter(x2, y1, label="Product B", color = "orange", marker = "x")
plt.scatter(x3, y1, label="Product C", color = "blue", marker = "*")

plt.title("frequency of sales",  fontsize=20,
                                color = "Black",
                                fontweight = "bold",
                                family = "arial")


plt.xlabel("Months", fontsize=15,
                     color = "Blue",
                     fontweight = "bold",
                     family = "arial")

plt.ylabel("Sales", fontsize=15,
                     color = "Red",
                     fontweight = "bold",
                     family = "arial")

plt.show()
