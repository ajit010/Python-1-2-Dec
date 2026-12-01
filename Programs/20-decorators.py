
## Decorator - @Property

class Product:

    def __init__(self,name,price):
        self.name = name
        self.price = price

    @property

    def price(self):
        return self._price

    @price.setter

    def price(self,value):

        if value <= 0:
            raise ValueError("Price must be positive")

        self._price = value


laptop = Product("Laptop", 50000)

laptop.price = -500