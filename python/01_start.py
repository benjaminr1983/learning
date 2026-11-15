## START
print("Hello World")

## IMPORT Functions
from math import *                # imports external code
## CREATE Form
print("    /|")
print("   / |")
print("  /  |")
print(" /   |")
print("/____|")

## VARIABLE & DATASTRUCTURE
# DESCRIPTION
name = "George"             # STRING
age = 115                   # INTEGER
value = True                # BOOLEAN
usr_value = input("enter your age: ")
# EXAMPLE
age = "115"
print("There once was a man named "+ name + ", ")
print("he was "+ age +" years old.")
print("He really liked the name "+ name +", ")
print("but didn't like being "+ age +".")

## STRING MANIPULATION
print("George is 115\nMary is 110")     # new Line
print("George is\" new in Innsbruck")   # Backslash will be interpreted as regular text
print(name.upper())                     # Methods to manipulate Text
print(name[1])                          # Index of STRING starts with 0

## INTEGER MANIPULATION
print(2+2)                              # ADDITION
print(2-2)                              # SUBTRACTION
print(2*2)                              # MULTIPLICATION
print(2/2)                              # DIVISON
print(10%3)                             # MODULUS | gives the remainder

print(abs(-8))                          # ABSOLUT
print(pow(2,3))                         # X^Y
print(max(4,9))                         # prints higher value
print(min(4,9))                         # prints lower value
print(round(3.7))                       # rounds to the full number

print("Hello, you are " + str(usr_value) +" years old")
