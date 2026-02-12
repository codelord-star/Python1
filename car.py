class Car:
    def __init__(self,Brand,model,year,color):
        self.brand = Brand
        self.model = model
        self.year = year
        self.color = color
    def __str__(self):
        return f'{self.brand} {self.model} {self.year} {self.color}'
    def display_info(self):
        return f"{self.brand} {self.model} of {self.year} is {self.color}"

#Creating object
car1=Car('Toyota','Corolla',2022,'White')
car2=Car('Tesla','Model 3',2023,'Red')
car3=Car('BMW','X5',2021,'Black')

print(car1)
print(car2)
print(car3)

#Calling the object attribute
print(car1.model)
print(car2.brand)
print(car3.color)

#Calling display_info()
print(car1.display_info())
print(car2.display_info())
print(car3.display_info())





