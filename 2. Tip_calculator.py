print("Welcome to the tip calculator!")
bill = float(input("What was the total bill? $"))
tip = int(input("What percentage tip would you like to give? 10 12 15 "))
people = int(input("How many people to split the bill? "))
tip_percentage = tip/100
tip_amount = bill * tip_percentage
print(f"Total tip amount:${tip_amount}")
final_bill = bill + tip_amount
print(f"Final bill along with total tip amount: ${final_bill}")
amount_per_person = final_bill / people
print(f" Amount per should be paying is: ${amount_per_person}")
final_amount = round(amount_per_person, 2)
print(f"Each person should pay: ${final_amount} as total contribution")

# for additional information
print(f"Tip amount per person:${format(((final_bill-bill)/people),".2f")}")


