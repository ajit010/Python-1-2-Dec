# def create_order(product, quantity=1):
#     print(f"Product: {product}, Quantity: {quantity}")

# create_order("Laptop", 2)   ## Positional

# create_order(quantity=3, product="Mouse")   ## Keyword

# create_order("Keyboard")    ## Default


def add_product(product, cart=[]):
    cart.append(product)
    return cart

print(add_product("Laptop"))
print(add_product("Mouse"))