print("Welcome to Python Pizza Deliveries!")
size = input("What size pizza do you want? S, M or L: ")
pepperoni = input("Do you want pepperoni on your pizza? Y or N: ")
extra_cheese = input("Do you want extra cheese? Y or N: ")

# 1. Price based on their sizes
bill = 0
if size == "S":
    bill += 15
elif size == "M":
    bill += 20
elif size =="L":
    bill +=25
else:
    print("You entered the wrong size!")

# 2. Price based on their pepperoni
if pepperoni == "Y":
    if size == "S":
        bill += 2
    else:
        bill += 3
# else:
 #   print("You didn't added pepperoni")

# 3. For extra cheese
if extra_cheese == "Y":
    bill += 1

print(f"Your final bill is: ${bill}.")
