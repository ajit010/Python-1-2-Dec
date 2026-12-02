## First assertion


def calculate_total(price,quantity):
    return price * quantity


result = calculate_total(500,2)

# assert result == 1000  ## It will pass

# assert result == 1200 ## assertion error 

assert result == 1500, "Incoorect billing amount"

print("Test passed")