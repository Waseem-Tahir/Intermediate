# decorators function 2.

# def decorators_func(arg_func):
#     def wrap_func(*arg,**kwarg):
#     #  print("awesome")
#      return arg_func(*arg,**kwarg)
#     return wrap_func

# @decorators_func
# def oth_func(a,b):
#     print("this is oth_func")
#     return a+b
    
# print(oth_func(4,3))


# other somes ----

from functools import wraps   # you can't given any other name for on the place of wraps.
def decorators_func(arg_func):
    @wraps(arg_func)
    def wrap_func(*arg,**kwarg):
     '''this is wrapper func'''
    #  print("awesome")
     return arg_func(*arg,**kwarg)
    return wrap_func
@decorators_func
def oth_func(a,b):
    '''this is oth func'''
    print("this is oth_func")
    s=(f"sum of the two no is {a+b}")
    return s
    
print(oth_func(4,3))
oth_func(3,4)
# print(oth_func.__doc__)
# print(oth_func.__name__)







