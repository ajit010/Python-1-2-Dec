## Convert API Responses to Python data


import requests

response = requests.get("https://dummyjson.com/products/2", timeout=10)

response.raise_for_status()

product = response.json()

print(type(product))

print("Product ID: ", product["id"])
print("Name: ", product["title"])
print("Price: ", product["price"])