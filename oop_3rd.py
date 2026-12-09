# oop exercise3
# in this exercise use class and instance and find how many instace is presence in the program.

class Count:
    coun=0
    def __init__(self,objname):
        Count.coun +=1
        self.objname=objname
    
ins1=Count('Muhammad')
print(ins1.objname)
ins2=Count('Waseem')
print(ins2.objname)
print(Count.coun)