#stores data in key value pairs
student={
    "name":"Mike",
    "age":20,
    "city":"Nairobi"
}
print(student)
print(type(student))

#accessing the value
print(student["name"])
print(student["age"])

#change value
student["city"]="Mombasa"
print(student)

#adding key value
student["course"]="Fullstack"
print(student)

#print all keys .keys()
print(student.keys())

#all values .values()
print(student.values())

#items()
print(student.items())

#others

#loop through the keys
for a in student.keys():
    print(a)

#loop through all values
for b in student.values():
    print(b)

#loop through all keys and values
for x,y in student.items():
    print(x,":",y)