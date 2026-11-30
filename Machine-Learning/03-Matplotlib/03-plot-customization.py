import matplotlib.pyplot as plt

import numpy as np

x = np.array([12, 13, 14, 15, 16])

y1 = np.array([102, 103, 104, 105, 106])

y2 = np.array([120, 130, 140, 150, 160])

customization = dict(marker=".",
                     markersize="10",
                     markerfacecolor="Blue",
                     markeredgecolor="Red",
                     linestyle="dashdot",
                     color="Blue",
                     linewidth="2")

plt.plot(x, y1, **customization)
plt.plot(x, y2)

plt.show()
