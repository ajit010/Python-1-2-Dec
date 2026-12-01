# List of Dictionaries 

products =  [{"id":101, "name":"laptop", "price": 50000},
            {"id":102, "name":"mouse", "price": 5000},
            {"id":103, "name":"keyboard", "price": 10000}]

print(products[0]["name"])

for product in products:
    print(product["name"], product["price"])