## String Operations n methods

product = "Wireless Keyboard"

print(product.lower()) ## Lowercase
print(product.upper())   ## Uppercase
print(product.strip())  ##  Removes surrounding whitespace
print(len(product))
print(product.replace("Keyboard", "Mouse"))


print(product[0])
print(product[-2])
print(product[0:8])

print("Keyboard" in product)

print(product.split())



## Normally Customize Input  (make case-insensitive)
## Business Use case (Laptop, laptop or LAPTOP will return the result)

search = input ("Search Product: ").strip().lower()

product = "Laptop"

if search == product.lower():
    print("Product found")
else:
    print("Product not found")


