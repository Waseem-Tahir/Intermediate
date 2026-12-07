# discount in the price exercise 

class Laptop:
    def __init__(self,laptop_name,laptop_model,laptop_price):
        self.laptop_name=laptop_name
        self.laptop_model=laptop_model
        self.laptop_price=laptop_price
    def laptop1(self):
        self.laptop_price=10000
    def laptop2(self):
        self.laptop_price=20000
    def discount(self,dis_num):
        disn=((dis_num/100)*self.laptop_price)
        
        return self.laptop_price-disn
l1=Laptop('Hp','34x2',10000)
print(l1.discount(50))
