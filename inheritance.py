#super/parent class
class Animal:
    def __init__(self,name):
        self.name = name
    def speak(self):
        return f'Hello'
    def parentmethod(self):
        return f'Hello from parent class'

#Child/sub class
class Dog(Animal):
    def childmethod(self):
        return f'Hello from child method'
    def speak(self):
        return f'bark bark'

class Cat(Animal):
    def childmethod(self):
        return f'Hello from child method'
    def speak(self):
        return f'meow meow'
#Creating an object
mydog=Dog('Simba')
print(mydog.name)

#calling the method from super class
print(mydog.parentmethod())

#overides the parent speak method
print(mydog.childmethod())

#Creating object
mycat=Cat('Freddy')
print(mycat.name)

#calling the method from super class
print(mycat.parentmethod())

#overides the parent speak method
print(mycat.childmethod())