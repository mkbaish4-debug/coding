
import matplotlib.pyplot as plt
import numpy as np

categories = ["Carrot", "Milk", "Eggs", "Bread", "Cheese"]
quantity = [20, 30, 30, 12, 34]

plt.title("Consumption")

plt.bar(categories, quantity)
# plt.barh(categories, quantity)

plt.xlabel("Categories")
plt.ylabel("Quantity")

plt.show()
