class Employee:
    def __init__(self, name,job,salary,contact):
        self.name = name
        self.job = job
        self.salary = salary
        self.contact = contact
    def __str__(self):
        return f'{self.name} {self.job} {self.salary} {self.contact}'
    def dislplay_info(self):
        return f'{self.name} {self.job} {self.salary} {self.contact}'

#creating object
employee1=Employee("Mark","System Analyst",175000,"0712345678")
employee2=Employee("Pauline","Database Manager",150000,"0787654321")
employee3=Employee("Jack","Software Engineer",200000,"0776324762")
employee4=Employee("Jane","Web Designer",150000,"0752136413")

print(employee1)
print(employee2)

print(employee3.name)
print(employee4.job)