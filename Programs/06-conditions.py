# Conditional statements


amount = float(input("Enter order amount:"))

if amount >= 5000:
    discount=20
elif amount >= 2000:
    discount=10
else:
    discount=0

final_amount = amount - (amount * discount/100)

print(f"Discount: {discount}%")

print(f"Payable Amount: {final_amount:.2f}")
