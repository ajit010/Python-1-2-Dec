## Process CSV Files


# import csv

# products = [
#     [101, "keyboard", 50000, 10], 
#     [102, "mouse", 1000, 50], 
#     [103, "monitor", 20000, 8]
#     ]

# with open("products.csv", "w", newline="", encoding="utf-8") as file:

#     writer = csv.writer(file)

#     writer.writerow(["id", "prod_name", "price", "stock"])

#     writer.writerows(products)



## Writing dictionaries into CSV


import csv

orders = [
    {"order_id": 1, "customer_name": "Aman", "amount":4000},
    {"order_id": 2, "customer_name": "Rahul", "amount": 5000} 
    ]

with open("sales.csv", "w", newline="", encoding="utf-8") as file:

    writer = csv.DictWriter(file, fieldnames=["order_id", "customer_name", "amount"])

    writer.writeheader()

    writer.writerows(orders)
