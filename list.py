#list - collection of items stored in ani variable
#they are ordered, changeable and allow duplicates
students=["John","Mary","Kevin","Emily"]
print(students)
print(type(students))
mynum=[23,43,656,234,5636,24,5345,245,25,32,4]
print(mynum)
print(type(mynum))

#list constructor lis()
mycourses=list(("html","css","javascript","python"))
print(mycourses)
print(type(mycourses))

#accessing list items using the index
print(students[1])
print(students[2])
print(mycourses[-1])

#list methods len(), insert(), remove()
#len()
print(len(mycourses))
print(len(students))

#append()-adds an item to the end
students.append("John")
print(students)

#remove()-removes a list item
students.remove("John")
print(students)

#insert()-ads an element at a specific index
students.insert(2,"Jacob")
print(students)

#pop()-removes last item
students.pop()
print(students)


#sort()
students.sort()
print(students)

#clear()
students.clear()

#LOOP
for a in students:
    print(a)
for x in mycourses:
    print(x)