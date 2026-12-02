## File Processing (Writing data to a file):


# file = open("orders.txt", "w", encoding="utf-8")

# file.write("Order 101: Laptop\n")
# file.write("Order 102: Keyboard\n")

# file.write("Order 101: Laptop\nOrder 102: Keyboard\n")

# Using writelines()

# orders = ["Order 101: Laptop\n", "Order 102: Keyboard\n"]

# file.writelines(orders)

# file.close()


## Reading an existing file 

# file = open("orders.txt", "r", encoding="utf-8")

# content = file.read()

# print(content)

# file.close()


## Append data

file = open("orders.txt", "a", encoding="utf=8")

file.write("Order 103: Mouse\n")

file.close()

## Read again 

file = open("orders.txt", "r", encoding="utf=8")

content = file.read()

print(content)

file.close()