## Python lists and use Numpy on it ...
import numpy as np

prices_list = [400, 700, 3600, 300, 900]

##  ndarray --- n-dimensional array  ##


prices_array = np.array([400, 700, 3600, 300, 900])

print(type(prices_list))

print(type(prices_array))


print(prices_list * 2)
print(prices_array * 2)

