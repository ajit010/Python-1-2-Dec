# Iterating and Sort in Lists

prices = [50000, 1500, 3000, 12000]

for price in prices:
    print(price)

print("Minimum: ", min(prices))
print("Maximum: ", max(prices))
print("Total: ", sum(prices))

prices.sort()

print("Sorted prices:", prices)