# def calculate_bill(price, quantity, discount=0):

#     subtotal = price * quantity

#     discounted_amount = subtotal * discount / 100

#     return subtotal - discounted_amount

# print(calculate_bill(1500,2,10))


# Lambda Function 

# def square(number):

#     return number ** 2

# print(square(5))


initial_prices = [500, 1000, 1500, 2000]

discounted_prices = list( map (lambda price: price * 0.5, initial_prices))

print(discounted_prices)

