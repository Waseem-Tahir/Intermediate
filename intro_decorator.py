# decorators --> decorators enhance the functionality of other function.
# @ use for decorators shortcut method.
def decorator_func(func):
    print("hi how are you ")
    # func2()
    return func
def func1():
    print("this is func1 ")
def func2():
    print ("this is func2")
func1=decorator_func(func2)
func2()

# 2nd method --- known for shortcut method.
@decorator_func
def fun3():
    print("this is fun3")
fun3()