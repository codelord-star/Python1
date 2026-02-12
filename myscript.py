#import everything
#   import mymodule

#import only the function you want
#   from mymodule import twonums

from mymodule import twonums,displayinfo
print(twonums(50,40))
print(displayinfo("John","USA"))

import mymodule
print(mymodule.twonums(30,40))
print(mymodule.displayinfo("Jacob","Kenya"))

