#Function with return keyword returns a value

#function that addds two numbers and returns the
def addtwonumbers(num1,num2):
    sum=num1+num2
    return sum
#calling the function
result=addtwonumbers(10,20)
print("The sum is",result)

#way 2
print(addtwonumbers(10,20))

#function that multiplies two numbers
def multiplynumbers(a,b):
    return a*b
#calling the function
print(multiplynumbers(10,20))

#function that determines odd or even number
def oddorevennumber(f):
    if f%2==0:
        print(f"{f} is an even number")
    else:
        print(f"{f} is an odd number")

oddorevennumber(10)
oddorevennumber(11)

#function that prints student name and course
def student_info(name,course):
    print(f"{name} does {course}")

student_info("Jacob","Fullstack")
student_info("Lucy","Cybersecurity")

#A function that finds the maximum of two numbers
def maxnumber(number1,number2):
    if number1>number2:
        print(f"{number1} is greater than {number2}")
    elif number1<number2:
        print(f"{number2} is greater than {number1}")
    else:
        print(f"The two numbers are equal")

maxnumber(15,20)
maxnumber(10,6)
maxnumber(15,15)

#also
def maximum(n1,n2):
    return max(n1,n2)

print(maximum(15,20))
print(maximum(10,6))
print(maximum(15,15))