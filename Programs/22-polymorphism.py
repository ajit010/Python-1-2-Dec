## Polymorphism 

class CardPayment:

    def pay(self, amount):

        print(f"Card payment of Rs. {amount}")


class UPIPayment:

    def pay(self, amount):

        print(f"UPI payment of Rs. {amount}")


class CashPayment:

    def pay(self, amount):

        print(f"Cash payment of Rs. {amount}")


payments = [
    CardPayment(),
    UPIPayment(),
    CashPayment()
]

for payment in payments:

    payment.pay(1500)