# class as a contructor
class Person:
   def __init__(self,first_name,last_name,age):
      self.first_name=first_name
      self.last_name=last_name
      self.age=age
   @classmethod
   def class_cons(cls,string):
      first_name,second_name,age = string.split(",")
      return cls(first_name,second_name,age)
   def full_name(self):
      return f'{self.first_name} {self.last_name} {self.age}'

p1=Person.class_cons('waseem, tahir ,24')  # --> class as a costructor.
print(p1.full_name())
   