# decorator with argument.
from functools import wraps
def decorator(argument):
    def underdecorator(args1):
        @wraps(args1)
        def uiudecorator(*args,**kwargs):
            
            if all([type(e)==argument for e in args or kwargs]):
              return args1(*args,**kwargs)
            return ('invalid kwargs')
        return uiudecorator
    return underdecorator
@decorator(str)
def str_func(*string):
    stri=''
    for i in string:
        stri +=i
    return stri                     
print(str_func('mas',' was',' irf',1))