#Class is a blue print for creating objects
#An object is an instant of a class
#Objects contain attributes/properties and methods
#student attributes-name,age
#methods are what it can do
class Student:
    #constructor
    #Automatically called when creating an object
    def __init__(self,name,age,course):
        self.name=name
        self.age=age
        self.course=course
    def __str__(self):
        return f'Name is {self.name} age: {self.age} course: {self.course}'
        #return f"Name: {self.name}\nAge: {self.age}\nCourse: {self.course}"
    #A method that returns the email
    def getemail(self):
        return f'{self.name} @emobilis.co.ke'
    #A method that displays student name and course(user defined)
    def display_info(self):
        return f'The student name ia {self.name} and they are learning {self.course}'

#Creating an object
#Objectname=class name(values)
student1=Student("Jason",18,"MIT")
student2=Student('Merlin',17,'Cybersecurity')
student3=Student('Meave',18,'Data Science')
print(student1)
print(student2)
print(student3)

#access the attribute values
print(student1.name)
print(student1.age)
print(student2.name)
print(student2.age)

#calling the getemail()
print(student1.getemail())
print(student3.getemail())

#calling display_info()
print(student1.display_info())
print(student2.display_info())
print(student3.display_info())