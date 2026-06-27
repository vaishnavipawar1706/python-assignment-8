# why is from module import * discouraged in professional code?
'''Bcaz it makes the code harder to read,maintain and debug'''
#It imports everything from the module into your current  namespace.
#we may accidentally overwrite existing variables of functions.

from math import *
print(10)