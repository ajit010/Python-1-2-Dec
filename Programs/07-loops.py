# # Loops Examples 

# for number in range(1,10):
#     print(number)


# Quanity based billing 

# price = 500

# for quantity in range (1,11):
#     total = price * quantity

#     print(f"Quantity: {quantity}, Total: {total}")


# While Loop


# stock = 10

# while stock > 0:
#     print(f"Selling Product. Available stock : {stock}")
#     stock -= 1

# print("Out of Stock")



## Loop Control --- break (terminate loop)

# for order in range(1,5):
#     if order==3:
#         break

#     print(order)


## continue -- skip the iteration

# for order in range(1,5):
#     if order==3:
#         continue

#     print(order)


## pass -- do nothing


for order in range(1,5):
    if order==3:
        pass             ## Implement for later stages 

    print(order)


