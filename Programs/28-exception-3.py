## Raise Exceptions


def vaildate_quantity(quantity):

    if quantity <= 0:

        raise ValueError("Quantity must be positive")

    print("Quantity Accepted")

try:
    vaildate_quantity(6)

except ValueError as error:
    print(error)