#what happens if a module contains print statements outside any func?

'''Means that statement is executed immediately when the module is imported
Such statements are called top-level statements and run during import process'''

#module1.py
print("welcome")

def fun():
    print("Hello")

#main.py
import module1
print("Main program")         # welcome Main program
