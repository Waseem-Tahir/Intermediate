# more practices of all and any functions

def d(*arg):
    m=0
    if any([(type(i)==int or type(i)==float )for i in arg ]):
        return (m+s for s in arg)
        

        # for s in arg:
        #     m +=s
        # return m
    else:
        return ("sorry")
print(d(1,2,3,4))
