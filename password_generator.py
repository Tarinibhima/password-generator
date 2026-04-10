import random
import string

length = int(input("Enter the number of letters: "))
numbers = input("Include numbers (y/n): ")
symbols = input("Include symbols (y/n): ")

characters = string.ascii_letters

if numbers=="y":
    characters+=string.digits

if symbols=="y":
    characters+=string.punctuation

password=""

for i in range(length):
    char=random.choice(characters)
    password+=char

print("\nGenerated password:",password)
