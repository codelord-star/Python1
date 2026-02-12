"""A program that asks for number then checks if its positive, negative or zero"""
num=int(input("Enter number"))
if num>0:
    print(f"{num} is positive")
elif num<0:
    print(f"{num} is negative")
else:
    print(f"The number is zero")