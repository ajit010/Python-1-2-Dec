## Import Module


import billing_demo

amount = 7000

discount = billing_demo.calculate_discount(amount)

print ("Discount: ", discount)

print("Payable amount: ", amount - discount)    