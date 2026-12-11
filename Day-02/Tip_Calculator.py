print("Welcome to the tip calculator :)")
amount=(float(input("Enter the total bill amount $")))
tip=int(input("What percentage of tip would you like to give? 10, 15, 20, 25 or Custom "))
#tip_amount=float((tip/100)+1)
people=int(input("How many people would you like to dived it into? "))
calc=(amount*(1+tip/100))/people
print(f'Each person should pay {round(calc, 2)}')