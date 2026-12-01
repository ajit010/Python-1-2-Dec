# Order Processing 

total_sales = 0

for order in range(1,5):

    amount = float(input(f"Enter order {order} amount: "))

    if amount <= 0:
        print("Invalid order.Skip it")

    total_sales += amount

print(f"Total sales: Rs. {total_sales:.2f}")
