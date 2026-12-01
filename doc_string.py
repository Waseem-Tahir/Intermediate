# doc string 
# doc string is used when you forget in complex programing the specific func is what
#  is it purpose then you simple call it with docstring method.

def sum(a,b):
    '''this function takes two interger and return it's sum''' # this is docstring method.
    return(a+b)
def len(c):
    '''this function is takes the string or data and return it's lenth'''
    return len(c)
    
print(sum.__doc__)
print(len.__doc__)

# help function
# it is used at that time you you need to know the func what it's purpose.
# example
print(help(max))  # --> help funciton method
