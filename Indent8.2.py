# why indentation mandetory in py while it is optional in lang like C,C++, or java?
'''Bcaz it defines the block of code of if an if statement,loop or function
python does not use {}
'''

'''In c,c++, indentation is optiona;l bcaz blocks of code are defined using {} not spaces or tabs'''

if True :
    print("Hello")
    print("World")  # indentation tells that both prints belongs to if block

if (1){
    print("Hello")
    print("World") # here,{} define the block,so indentation is only for readabilty.
}