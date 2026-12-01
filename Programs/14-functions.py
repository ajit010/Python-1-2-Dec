# def greet():
#     print("Welcome to Python")


# greet()


# def calculate_total(price, quantity):
#     total = price * quantity
#     return total

# amount = calculate_total(1500,4)

# print("Total is: ", amount)



# def add(a,b):
#     return a+b

# result = add(10,20)

# print(result)

# new_result = result * 2

# print(new_result)


# Return Multiple Values :


def calculate_bill(price, quantity):
    subtotal = price * quantity
    discount = subtotal * 0.1
    final_amount = subtotal - discount

    return subtotal, discount, final_amount   # values as tuple

subtotal = calculate_bill(1500,4)

print(subtotal)




# subtotal, discount, final_amount = calculate_bill(1500,2)

# print(subtotal)
# print(discount)
# print(final_amount)