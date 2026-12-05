# oop exercise 2
# oop exercise in which it state that the model,version and price of a laptop.

class Lap:
    def __init__(ins,n,m,p):
     ins.name_of_laptop=n
     ins.model_of_laptop=m
     ins.price_of_laptop=p
     ins.name_and_price=n+' '+p

lapt1=Lap("HP","version_7",'30000')
print(lapt1.name_of_laptop)
print(lapt1.name_and_price)
lapt2=Lap("DELL",'version_9',"80000")
print(lapt2.model_of_laptop)

