# Initializing Objects 

class Product:

    def __init__(self, name, price, stock):

        self.name=name
        self.price=price
        self.stock=stock

    def display(self):
        print(f"{self.name} | {self.price} |  {self.stock}")

    def sell(self, quantity):

        if quantity <= 0:
            print("Invalid quantity")

        elif quantity > self.stock:
            print("Insufficient stock")

        else: 
            self.stock -= quantity
            print(f"Sold {quantity} units")


        


laptop = Product("Dell-Laptop", 50000, 20)
mouse = Product("Logitech-wirless-mouse", 2000, 10)

laptop.sell(2)

laptop.display()
mouse.display()

laptop.sell(100)
        