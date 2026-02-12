student_name="Jacob"
last_name="Hagee"

#+-concatenation
print(student_name +" "+ last_name)
my_course="fullstack software development"
print(my_course)

#strings methods find(), Upper(), Lower(), Title()
print(my_course)
print(my_course.upper())
print(my_course.title())
print(my_course.find("s"))
print(my_course.replace("fullstack","python"))

#len()
print(len(my_course))

#substring/slicing
my_fav="python"
print(my_fav)
print(my_fav[0:3])
print(my_fav[2:])
print(my_fav[:4])
print(my_fav[::2])
print(len(my_fav))

text="fullstack"
print(text[0:4])
print(text[4:])
print(text[:7])

#fstring
name="Mary"
fav_hobby="reading"
print(f"my name is {name} and I love {fav_hobby}.")

#escape characters \n-newline \t-tab
print("hello \nthis goes to new line")
print("name: \t course:")

#\"
print("She said \"hi\"")
print("\"Don't just play on your phone, program it,\" Barak Obama.")
print("She said,\"I love python programming.\"")

#\'
print('It\'s a good day')

#operaters
#arithmetic(+,-,*,/)
x=12
y=20
#addition
print(f"The sum of {x} and {y} is {x+y}")

#subtraction
sub=y-x
print(sub)

#multiplication
print(f"The product of {x} and {y} is {x*y}")

#division
print(f"The division of {y} and {x} is {y/x}")

#modulus-remainder of division
print(f"The remainder of {x} and {y} is {y%x}")

#power **
print(f"{x} power 3 is {x**3}")

#comparison operators <,>,==,<=,>=(Output is a boolean value{true or false}
#>
print(f"Is {x} greater than {y}? {x>y}")

#<
print(f"Is {x} less than {y}? {x<y}")

#==
print(f"Is {x} equal to {y}? {x==y}")

#>=
print(f"Is {x} greater than or equal to {y}? {x>=y}")

#<=
print(f"Is {x} less than or equal to {y}? {x<=y}")

#!=
print(f"Is {x} not equal to {y}? {x!=y}")

#LOGICAL OPERATORS-and,or & not
#and-returns true if both expressions are true
z=3
print(z<10 and z>1)
print(z<10 and z>5)

#or-returns true if at least one of the expressions is true
print(z<10 or z>1)
print(z<10 or z>5)
print(z>10 or z<1)

#not-returns true if the expression is false
print(not(z<5))
print(not(z>5))

#ASSIGNMENT OPERATORS-Assign a value to an operator- =,+=,-=
#=
a=20
print(a)

#+=
a+=5
print(a)

#-=
a-=3
print(a)