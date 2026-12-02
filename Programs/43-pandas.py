## Pandas demo

import pandas as pd

prices = pd.Series([7000, 1500, 800], index=["Laptop", "Keyboard", "Mouse"])

print(prices)

print(prices["Laptop"])

print(prices.mean())