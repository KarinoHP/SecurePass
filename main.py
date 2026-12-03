import string
import secrets
ask1 = int(input("Length of your password: "))
ask2 = input("Do you want to use capital letters? ").lower().strip()
ask3 = input("Do you want to use small letters? ").lower().strip()
ask4 = input("Do you want numbers to be involved in your password? ").lower().strip()
ask5 = input("Do you want special characters involved in your password? ").lower().strip()


while ask1 <= 0:
    print("Password length must be greater than 0!")
    ask1 = int(input("Length of your password: "))



while ask2 != "yes" and ask2 != "no":
    print("Please enter either 'yes' or 'no'.")
    ask2 = input("Do you want to use capital letters? ").lower().strip()
while ask3 != "yes" and ask3 != "no":
    print("Please enter either 'yes' or 'no'.")
    ask3 = input("Do you want to use small letters? ").lower().strip()
while ask4 != "yes" and ask4 != "no":
    print("Please enter either 'yes' or 'no'.")
    ask4 = input("Do you want numbers to be involved in your password? ").lower().strip()
while ask5 != "yes" and ask5 != "no":
    print("Please enter either 'yes' or 'no'.")
    ask5 = input("Do you want special characters involved in your password? ").lower().strip()

characters = ""
if ask2 == "yes":
    characters += string.ascii_uppercase

if ask3 == "yes":
    characters += string.ascii_lowercase

if ask4 == "yes":
    characters += string.digits

if ask5 == "yes":
    characters += string.punctuation

if characters == "":
    print("You must select at least one character type!")






password = ""
counter = 0
while counter < ask1:
    password += secrets.choice(characters)
    counter += 1
print(password)
