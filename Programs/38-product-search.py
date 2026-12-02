## Search a Product :

## Parsing query parameters and request headers :

import requests

url = "https://dummyjson.com/products/search"

parameters = {
    "q" : "laptop", 
    "limit" : 5
    }

headers = {
    "Accept": "application/json",
    "User-Agent": "PyShop-Training/1.0"
}

response = requests.get(url, params=parameters, headers=headers, timeout=10)

response.raise_for_status

print("Final URL: ", response.url)

data = response.json()


for product in data["products"]:

    print(
        product["title"],
        product["price"]
    )