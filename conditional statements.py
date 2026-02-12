#CONDITIONAL STATEMENTS
"""
IF STATEMENT -specific block of code to be executed if a condition id true
IF condition
    block of code to be executed if a condition id true
"""
m=10
if m<20:
    print(f"{m} is less than 20")
if m>5:
    print(f"{m} is greater than 20")

#if...else
"""
if condition:
    block of code executed if condition is true
else:
    block of code executed if condition is false
"""
age=12
if age>=18:
    print(f"you are eligible to vote")
else:
    print(f"you are not eligible to vote")

#get user input and check are aligible to drive
user_age=int(input("Enter your age"))
if user_age>=18:
    print(f"you are eligible to drive")
else:
    print(f"you are not eligible to drive")

#a program that asks user to enter a number, checks if the no. is even or odd
number=int(input("Enter a number"))
if number%2==0:
    print(f"{number} is even")
else:
    print(f"{number} is odd")
