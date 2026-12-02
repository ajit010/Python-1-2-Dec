## Exception Handling :


try:

    quantity = int(input("Enter quantity: "))

except ValueError as error:

    print("Invaid Quantity: ", error)

else:

    if quantity > 0:
        print("Valid Quantity: ", quantity)

    elif quantity < 0:
        print("The quantity should be positive no.")

    else:
        print("Zero is not a valid quantity no.")


finally:

    print("Input Operation Completed")



quantity = 50
company_name = "PyShop"

price = 367.50

print(f"My company {company_name} has a stock of {quantity} with a price tag of {price} per unit ..")




