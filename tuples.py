#tuples-store multiple elements in one variable
#They are ordered,unchangeable and allow duplicates
#Use normal brackets()
cities=('Nairobi', 'Cairo','Tripoli','Durban','New York')
print(cities)
print(type(cities))

#access items using index
print(cities[2])
print(cities[0])

#len()
print(len(cities))

#loop
for city in cities:
    print(city)