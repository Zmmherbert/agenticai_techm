# This is my very first Python program!
# print("Hello, World!")
# print("Welcome to Python programming")
# print("Let's get started with some basic concepts.")
# ------------------------------------- - ------------------------------------ #
# Ask firstname and lastname from the user and print a greeting message
# firstName = input("Enter your first name: ")
# lastName = input("Enter your last name: ")
# print("Hello, " + firstName + " " + lastName + "! Welcome to Python programming.")
# ------------------------------------- - ------------------------------------ #
# Calculation
# firstNumber = input("Enter your first number: ")
# secondNumber = input("Enter your second number: ")

# Convert the input strings to integers
# firstNumber = int(firstNumber) # conversion of string to integer
# secondNumber = int(secondNumber)

# addition = firstNumber + secondNumber
# multiplication = firstNumber * secondNumber
# print("The sum of the two numbers is: " + str(addition))
# print("The product of the two numbers is: " + str(multiplication))

# ------------------------------------- - ------------------------------------ #
# HUNT and fix this code snippet. There are some errors in the code
# import string
# import boolean
# import int
# int firstNumber = 20
# int secondNumber = 30
# string firstName = "John"
# boolean isStudent = True

# ------------------------------------- - ------------------------------------ #

firstNumber = input("Enter your first number: ")
secondNumber = input("Enter your second number: ")
# Convert the inputs string to integers
firstNumber = int(firstNumber) # conversion of string to integer
secondNumber = int(secondNumber)

# Condition to check if the inputs are positive or negative
# If a negative number is entered, print a message and exit the program

if firstNumber < 0 or secondNumber < 0:
    print("Please enter positive numbers only.")
    exit()
else:
    addition = firstNumber + secondNumber
    multiplication = firstNumber * secondNumber
    print("The sum of the two numbers is: " + str(addition))
    print("The product of the two numbers is: " + str(multiplication))