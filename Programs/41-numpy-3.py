## Numpy Demo :

import numpy as np

# sales = np.array([[100, 200, 500], [150, 300, 700]])

# print(sales[0,1])

# print(sales[:,1])


sales = np.array([1000,2000,5000,
                  1500,3000,7000])

matrix = sales.reshape(2,3)

print(matrix)

print(matrix.reshape(3,2))

print(matrix)

print(matrix.flatten())

