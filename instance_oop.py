# instance varieble
class Laptop:
  discount_rate=20
  def __init__(self,laptop_name,laptop_model,laptop_price):
    self.laptop_name=laptop_name
    self.laptop_model=laptop_model
    self.laptop_price=laptop_price
    self.laptop_detail=laptop_name+' '+laptop_model
  def  discount(self):
    dis= (self.discount_rate/100)*self.laptop_price  # --> use class name at the place of self if discount
    return self.laptop_price-dis                              # is keep constant 20 percent.

laptop1=Laptop('DELL','X3N100',40000)
laptop1.discount_rate=50
# print(laptop1.discount)
print(laptop1.__dict__)
print(laptop1.discount())
print(laptop1.laptop_detail)

  
