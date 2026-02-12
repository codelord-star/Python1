#performs a specific function
#def functionname():
    #block of code

#Creating a function
def greet():
    print("Hello, goodmorning")

#Calling the function
greet()
greet()

#Another function
def demo():
    print("This is a python function")

demo()

#Function with parameters
def greetings(first_name): #u can separate parameters with commas
    print("Hello good morning",first_name)

#calling the function
greetings("Jacob")
greetings("Moses")

#Function with multiple parameters
def chrome(name,age): #you can set a default value def chrome(name,age=18):
    print(f"Hello {name}, you are {age} years old")

#calling the function
chrome("Jacob",18)

#with default value
#chrome("Moses")

#Function to calculate area of a rectangle
def areaofrectangle(l,w):
    area=l*w
    print(f"Area of Rectangle is {area} squared metres")

#calling the function
areaofrectangle(30,20)
areaofrectangle(25,15)

#Area of a circle
def areaofcircle(r):
    area=3.14*r*r
    print(f"Area of the circle of radius {r}m is {area} squared metres")

areaofcircle(10)
areaofcircle(7)

