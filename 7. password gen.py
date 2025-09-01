#PASSWORD GENERATION

#1 EASY
'''import random

letters=['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']
digits=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
special=['!', '"', '#', '$', '%', '&', "'", '(', ')', '*', '+', ',', '-', '.', '/', ':', ';', '<', '=', '>', '?', '@', '[', '\\', ']', '^', '_', '`', 
'{', '|', '}', '~']

print("Welcome to our Password generator!")
password=" "
no_letters=int(input("Enter number of letters:"))
no_digits=int(input(f"Enter number of digits:"))
no_special=int(input(f"Number of special chars do want:"))

for i in range(1,no_letters+1):
    password+=random.choice(letters)

for i in range(1,no_digits+1):
    no_string=str(random.choice(digits))
    password+=no_string

for i in range(1,no_special+1):
    spec_string=str(random.choice(special))
    password+=spec_string

print(password)'''

#2 but the above code is printing the combinations in order
#thus for random
import random

letters=['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']
digits=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
special=['!', '"', '#', '$', '%', '&', "'", '(', ')', '*', '+', ',', '-', '.', '/', ':', ';', '<', '=', '>', '?', '@', '[', '\\', ']', '^', '_', '`', 
'{', '|', '}', '~']

print("Welcome to our Password generator!")
password_list=[]
no_letters=int(input("Enter number of letters:"))
no_digits=int(input(f"Enter number of digits:"))
no_special=int(input(f"Number of special chars do want:"))

for i in range(1,no_letters+1):
    password_list.append(random.choice(letters))

for i in range(1,no_digits+1):
    no_string=str(random.choice(digits))
    password_list.append(no_string)

for i in range(1,no_special+1):
    spec_string=str(random.choice(special))
    password_list.append(spec_string)

print(password_list)
random.shuffle(password_list)
print(password_list)

password=""
for char in password_list:
    password+=char
print(f"password is: {password} ")


