# how does py internally identify the start and end of code block using indentation?

''' Start of a block:  when a line ends with a colon(:) and the next line is 

    End of block :  when the indentation returns to the previos level
    
    python uses indentation instead of curly braces to define code blocks'''

if True:
    print("Hello")
print("Outside the if block ")
