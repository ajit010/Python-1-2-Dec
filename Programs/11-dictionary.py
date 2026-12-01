# Creating and Accessing Dictionaries 

product = {
    "id": 101,
    "name": "Laptop",
    "price": 50000,
    "stock": 10
}


print(product["name"])
print(product["price"])
print(product.get("stock"))
print(product.get("category", "Not Available"))