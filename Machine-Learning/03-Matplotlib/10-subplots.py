import matplotlib.pyplot as plt
import numpy as np

# Figure = The entire canvas.
# axes = An axes wihtin a figure is a plot.

x = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])

Figure, axes = plt.subplots(3, 4) # returns a tuple containing a figure and an array of axes objects.
# The first argument is the number of rows, and the second argument is the number of columns.

axes[0, 0].plot(x, x*2, color = "red")
axes[0, 0].set_title("x*2")

axes[0, 1].plot(x, x**2, color = "blue")
axes[0, 1].set_title("x**2")

axes[1, 0].bar(x, x**3, color = "green")
axes[1, 0].set_title("x**3")

axes[1, 1].plot(x, x**4, color = "orange")
axes[1, 1].set_title("x**4")

plt.tight_layout() # automatically adjusts the subplots to fit the figure area.
plt.show()
