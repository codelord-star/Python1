"""
while loop - Executes a code as long as the condition is true

while condition:
    block of code
"""

num=1
while num<=10:
    print(f"The number is {num}")
    num=num+1

#Print 10-20
num2=10
while num2<=20:
    print(f"The number is {num2}")
    num2=num2+1
    if num2==15:
        break #terminates loop

#print hello python  5 times
x=1
while x<=5:
    print("Hello, python")
    x+=1