

'''

Public  :  self.name 

Non-Public/Protected :  self._stock

Private :  self.__stock 


'''


# Encapsulation

class Product:

    def __init__(self, name, stock):

        self.name=name
        self.__stock=stock

    def get_stock(self):
        return self.__stock

    def sell(self, quantity):

        if 0 < quantity <= self.__stock:

            self.__stock -= quantity
            print("Sale Successful")

        else: 
            print("Invalid quantity or Insufficient stock")

laptop = Product("Laptop", 10)

print(laptop.get_stock())

laptop.sell(4)

print(laptop.get_stock())

print(laptop.__stock())


    