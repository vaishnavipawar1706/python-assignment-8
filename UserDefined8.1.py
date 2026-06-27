# Explain the steps to create and use a user-defined module.

#step 1 create a python file 
def greet():
    print("Hello,Vaish")
def add(a,b):
    return a + b

#step 2 create another file
import filename

filename.greet()
print(filename.add(10,2))

#step3 import the module using import file_name or from file_name import func_name
#step 4 call the required func or use the variables from the module