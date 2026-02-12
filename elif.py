#elif-to test for multiple conditions
"""
if...elif...else
if condition 1:
    block to be executed if condition 1 is true
elif condition 2:
    block to be executed if condition 2 is true
else:
    block to be executed if neither conditions are true

A program that asks for marks the assigns grades
80-100 - A
70-79 - B
60-69 - C
50-59 - D
ELSE - FAIL
"""
marks=int(input("Enter marks"))
if marks >= 80 and marks <= 100:
    print("A")
elif marks >= 70 and marks <= 80:
    print("B")
elif marks >= 60 and marks <= 70:
    print("C")
elif marks >= 50 and marks <= 60:
    print("D")
else:
    print("FAIL")

"""
A program that asks for age 
<18 - child
18-25 - young adult
26-40 - adult
41-60 - mature adult
>60 - elderly
"""
age=int(input("Enter age"))
if age<18:
    print("Child")
elif age>=18 and age<=25:
    print("Young adult")
elif age>25 and age<=40:
    print("Adult")
elif age>40 and age<=60:
    print('Mature adult')
elif age>60:
    print('Elderly')