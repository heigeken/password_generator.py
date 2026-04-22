import random
import string

length = int(input("Password Length:"))

use_symbols = input("Add Special Symbols? (y/n):")

base_characters = string.ascii_letters + string.digits

password = ""

password += random.choice(string.ascii_letters)

password += random.choice(string.digits)

if use_symbols == "y":
    password += random.choice(string.punctuation)

for i in range(length - len(password)):
    password += random.choice(base_characters)

password = list(password)
random.shuffle(password)
password = "".join(password)

print("Your Password:", password)