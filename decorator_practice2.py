# decorator_practice2
# in this program decorator function take call function in which it's check if the args are int 
#        it store in the speical var other wise the arg are not int then print "invalid credential."
from functools import wraps

def decorator(para_func):
    @wraps(para_func)
    def wrap_func(*arg,**kwargs):
        o=[type(r)==int for r in arg or kwargs]
        # for e in arg or kwargs:
        #     o=[]
        #     o.append(type(e)==int)
        if all(o):
            return para_func(*arg,**kwargs)
        else:
            print("invalid credential")
    return wrap_func
@decorator
def add_func(*args):
    total=0
    for a in args:
        total +=a
    return total
print(add_func(1,2,3,6,7))
print(add_func(2,4,6,8,(2,4,5)))
    
  