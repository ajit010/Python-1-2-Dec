## Magic Methods 

class Product:

    def __init__(self, product_id, name, price):

        self.product_id = product_id
        self.name = name
        self.price = price

    def __str__(self):

        return f"{self.name} - Rs. {self.price}"

    def __repr__(self):

        return (
            f"Product({self.product_id}, "
            f"{self.name!r}, {self.price})"
        )

    def __eq__(self, other):

        if not isinstance(other, Product):
            return NotImplemented

        return self.product_id == other.product_id


p1 = Product(101, "Laptop", 50000)
p2 = Product(101, "Laptop", 50000)

print(p1)
print(repr(p1))

print(p1 == p2)
print(p1 is p2)