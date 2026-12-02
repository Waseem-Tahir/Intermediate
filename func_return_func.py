# function returning function closure practice
def pow(x):
    def pow1(y):
     print(y**x)
    return pow1

square =pow(2)
square_of =square(3) # --> in this line pow of def pow1 is store in it now and 3 indicate var y.

cube =pow(3)
cube_of =cube(5)

    