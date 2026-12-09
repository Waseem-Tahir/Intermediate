# property of setter function
# setter() and getter()
class Student:
 def __init__(self,name,lastname,age):
  self.name=name
  self.lastname=lastname
  self._age=max(age,0)
 def full_name(self):
  return f"{self.name} {self.lastname}"
 @property
 def comple_info(self):
  return f"{self.name} {self.lastname} {self._age}"
 @property    # --> to make getter @property is used so you can fixed a setter of it.
 def new_age(self):
  return self._age
 @new_age.setter # --> also called setter decorator.
 def new_age(self,fnew_age):
  self._age=max(fnew_age,0)

s1=Student('muhammad','maisum',18)
print(s1.comple_info)
s1.new_age=17
print(s1.comple_info) # --> the function is called without write fun() symbol because of getter fun you 
                                   # it as attribute. 
print(s1.new_age)
