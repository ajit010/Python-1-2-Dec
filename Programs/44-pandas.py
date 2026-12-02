## Pandas Dataframe 

import pandas as pd

data = {
    "product_id": [101,102,103,104],
    "name": ["Laptop", "Keyboard", "Mouse", "Monitor"],
    "price": [70000, 6000, 2000, 25000],
    "stock": [10,20,46,90]
}


df = pd.DataFrame(data)

print(df)