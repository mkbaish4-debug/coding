import numpy as np

array = np.array([[[1, 2, 4], [2, 3, 4], [2, 3, 4]],
                 [[3, 5, 6], [2, 3, 7], [2, 3, 4]],
                 [[1, 2, 4], [2, 3, 4], [2, 3, 4]],
                 [[3, 5, 6], [2, 3, 7], [2, 3, 4]]])

# dimension of an array = Number of indeces(axes) needed to access it's elements.

print(array.ndim)
print(array.shape)
