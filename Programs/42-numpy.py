## Numpy Demo 

import numpy as np

orders = np.array([500, 1000, 2000, 5000, 3000])

discount_rates = np.where(
    orders >= 5000,
    0.20,
    np.where(
        orders >= 2000,
        0.10,
        0
    )     
)


discount_amounts = orders * discount_rates 

final_amounts = orders - discount_amounts

print("Original amounts: ", orders)

print("Discounted rates: ", discount_rates)

print("Discounted Amounts: ", discount_amounts)

print("Final Amounts: ", final_amounts)

print("Total revenue: ", np.sum(final_amounts))