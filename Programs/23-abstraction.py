## Abstraction  (payment -interface)

from abc import ABC, abstractmethod


class Payment(ABC):

    @abstractmethod
    def pay(self, amount):
        pass


class CardPayment(Payment):

    def pay(self, amount):

        print(f"Card payment: Rs. {amount}")


class UPIPayment(Payment):

    def pay(self, amount):

        print(f"UPI payment: Rs. {amount}")


payment = Payment()

payment.pay(5000)