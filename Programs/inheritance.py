# ## Inheritance :

# class Customer:

#     def __init__(self, name, email):
#         self.name = name
#         self.email = email


#     def display(self):

#         print(self.name, self.email)


# class PremiumCustomer(Customer):

#     def show_benefits(self):

#         print("Premium Customer Benefits")

# new_customer = PremiumCustomer("Ajit", "ajit.singh@techlanders.com")

# new_customer.display()
# new_customer.show_benefits()


## Method Overriding

class Customer:

    def __init__(self, name, email):
        self.name = name
        self.email = email


    def display(self):

        print(self.name, self.email)

    def membership_discount(self):
        print("Parent Class data")


class PremiumCustomer(Customer):

    def show_benefits(self):

        print("Premium Customer Benefits")

    def membership_discount(self):
        print("Child Class data")

new_customer = PremiumCustomer("Ajit", "ajit.singh@techlanders.com")

new_customer.display()
new_customer.show_benefits()

new_customer.membership_discount()