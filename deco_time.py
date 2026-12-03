# decorator time exercise
import time
from functools import wraps
def time_decorator(pfunc):
    @wraps(pfunc)
    def ufun(*arg,**kwargs):
        t1=time.time()
        r=pfunc(*arg,**kwargs)
        t2=time.time()
        tf=t2-t1
        print(pfunc.__doc__)
        print(f"this program took {tf} seconds for run")
        return r
    return ufun
@time_decorator
def decoratorcall(k):
    '''this function takes a no and print all the squares of the no from 1 to that'''
    no=[u**2 for u in range(1,k+1)]
decoratorcall(30)

  