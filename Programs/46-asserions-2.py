## Discounted Assertions 

def calculate_discount(amount):

    if amount >= 5000:
        return amount * 0.2

    elif amount >= 2000:
        return amount * 0.1

    return 0

assert calculate_discount(500) == 0

assert calculate_discount(2000) == 200

assert calculate_discount(3500) == 350

assert calculate_discount(5000) == 1000

assert calculate_discount(10000) == 2000

print("All five tests passed")