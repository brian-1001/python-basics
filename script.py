from intro import first_name, age
#import my module
#from mymodule import twonums
#print (my module.twonums(56))
from mymodule import twonums, display
from strings import last_name

print(twonums(56, 65))
print(display("jane", "martha", "24"))

import mymodule as am
am.twonums(56, 65)
print(am.twonums(56, 65))
am.display("kennedy", "john", "29")
print(am.twonums("kennedy", "john"))


