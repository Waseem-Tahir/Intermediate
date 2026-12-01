# function as an argument
def square(x):
    return x*x
def my_map(fun,p):
    o=[]
    for j in p:
        o.append(fun(j))
    return o
# map=map(func,l)
l=[1,2,3,4,5]
print(my_map(square,l))



# same is in this situation
lis=[1,2,3]
print(list(map(lambda p:p**2,lis)))
