import matplotlib.pyplot as plt
import numpy as np

x = [1, 2, 3, 4, 5]
y = [10, 20, 30, 45, 32]

plt.plot(x, y)

plt.xlabel("x-axis")

plt.ylabel("y-axis")

plt.title("Sample plot")

plt.grid(axis="y", color= "lightgray",
         linestyle = "dashed", linewidth = 2)

plt.show()
