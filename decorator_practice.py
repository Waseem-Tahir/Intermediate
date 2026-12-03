# decorator practice
from functools import wraps
def decorator1(function):
    @wraps(function)
    def fun2(*args,**kwargs):
        # '''this is fun2 function'''
        print(f"you are calling for {function.__name__} function")
        print(function.__doc__)
        return function(*args,**kwargs)
    return fun2
@decorator1
def add(a,b,c):
    '''this function takes 3 no's and find their sums'''
    return a+b+c
print(add(3,4,3))

    