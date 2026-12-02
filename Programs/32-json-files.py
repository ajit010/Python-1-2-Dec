## Writing JSON data

# import json

# orders = [
#     {"order_id": 1, "customer_name": "Aman", "amount":4000},
#     {"order_id": 2, "customer_name": "Rahul", "amount": 5000} 
#     ]


# with open("orders.json", "w", encoding="utf=8") as file:

#     json.dump(orders, file, indent=4)

# print("Products saved successfully ...")


## Reading Json data

import json

with open("orders.json", "r", encoding="utf-8") as file:

    orders = json.load(file)

for order in orders:
    print(order["customer_name"], order["amount"])