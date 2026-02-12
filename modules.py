#A python file that contains variables classes that can be used in another file/reused

#built-in modules
import math
import random
import datetime

print(math.sqrt(625))
print(math.pi)
print(math.pow(2,3))

import math as m
print(m.pi)

print(random.randint(1,15))

#Current date and time
print(datetime.datetime.now())
print(datetime.datetime.now().year)

today = datetime.datetime.now()
print(today.year)
print(today.month)
print(today.day)
print(today.hour)
print(today.minute)