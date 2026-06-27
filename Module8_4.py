# what are the diff ways to import a module? 

#import entire module
import math
print(math.sqrt(25))


# import specific fun
from math import sqrt
print(sqrt(49))

# import all functions
from math import *
print(sqrt(25))

# import with an alias
import math as m 
print(m.sqrt(25))

# which one is recommended and why?

#improves code readabilty
#bcaz makes the code clear and easy to read
#avoid mane conflicts between func from fidd modules


