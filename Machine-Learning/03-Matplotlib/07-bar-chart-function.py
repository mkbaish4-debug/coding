import matplotlib.pyplot as plt
import numpy as np

categories = ["Carrot", "Milk", "Eggs", "Bread", "Cheese"]
quantity = np.array([20, 30, 30, 12, 34])

colors = ["Green", "Blue", "Yellow", "Brown", "Orange"]


plt.title("Consumption")

plt.pie(quantity, labels = categories,
                  autopct = "%1.2f%%",
                  colors = colors,
                  startangle = -90,
                  shadow = True,
                  explode = (0.1, 0, 0, 0, 0))

plt.xlabel("Categories")
plt.ylabel("Quantity")

plt.show()



