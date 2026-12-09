import numpy as np
import matplotlib.pyplot as plt

x_train = np.array([1, 2, 3, 4, 3.2, 3.4, 2.3, 5.4]) #1000's of sq.ft.

y_train = np.array([100, 200, 350, 380, 500, 340, 250, 607]) # 1000's of dollars.

m = x_train.shape[0]
f_wb = np.zeros(m)


def compute_model_function(f_wb, w , b):
    for i in range(m):
        f_wb[i] = w*x_train[i] + b

    return f_wb

tmp_f_wb = compute_model_function(f_wb, 100, 0)

plt.plot(x_train, tmp_f_wb)

plt.scatter(x_train, y_train, marker = 'x', c = 'r', label = 'Actual Values')

plt.title('Predicting Housing Prices.')

plt.xlabel('Area in 1000s of sq. ft.')
plt.ylabel('Price in 1000s of dollars.')

plt.legend()
plt.show()
