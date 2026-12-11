# multiple inheritance
# isinstance,issubclass
# super() function
# method resolution order(MRO)
# method overriding

class Laptop:
 def __init__(self,name,model,price):
  self.names=name
  self.models=model
  self._price=price
 def full_name(self):
   return f"{self.names} {self.models} "
class Laptop_details(Laptop):  # deried / child class
 def __init__(self,name,model,price,ram,processor,battery):
  super().__init__(name,model,price)
#   Laptop.__init__(self,name,model,price)    
  self.ram=ram
  self.processor=processor
  self.battery=battery
 def full_details(self):
   return f"{self.full_name()} {self.ram} {self.processor} {self.battery}"
class Laptop_more_info(Laptop_details):
 def __init__(self,name,model,price,ram,processor,battery,f_pixel,b_pixel):
  super().__init__(name,model,price,ram,processor,battery)
  self.f_pixel=f_pixel
  self.b_pixel=b_pixel

# l1=Laptop('hp','pavilion',50000)
# l2=Laptop_details('dell','inspiron',60000,'8gb','i5','4000mah')
l3=Laptop_more_info('dell','inspiron',60000,'8gb','i5','4000mah','1080p','720p')
# laptop_details=Laptop_details('dell','inspiron',60000,'8gb','i5','4000mah')
# print(f'{laptop_details.full_name()} and price is {laptop_details._price}')
# print(f'{laptop_details.full_name()} {laptop_details._price}')
# print(help(Laptop_more_info))
# print(help(Laptop_details))
# print(issubclass(Laptop_details,Laptop))
# print(isinstance(l2,Laptop))
print(isinstance(l3,Laptop_details))
