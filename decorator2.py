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

def decorators_func(arg_func):
    def wrap_func(*arg,**kwarg):
    #  print("awesome")
     return arg_func(*arg,**kwarg)
    return wrap_func



@decorators_func
def oth_func(a,b):
    print("this is oth_func")
    return a+b
    
print(oth_func(4,3))
print(oth_func.__doc__)
print(oth_func.__name__)



