# # classes and objects


# class Product:       # Define a class

#     def display(self):
#         print("This is a product")

#     # display -- Instance Method

# laptop = Product()   # create instannce of class

# mouse = Product()


# Product.display(laptop)

# laptop.display()



## Object Attributes

class Product:
    pass



laptop = Product()

laptop.name = "Dell-Laptop"
laptop.price = 50000

mouse = Product()

mouse.name = "Logitech-Mouse"
mouse.price = 2000

print(laptop.name, laptop.price)
print(mouse.name, mouse.price)