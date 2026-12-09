# static varielble
# static varielble is not any proper connection with class but in some connection it will be used.
class Person:
  def __init__(self,first_name,second_name,age):
   self.first_name=first_name
   self.second_name=second_name
   self.age=age
  @staticmethod
  def hellow():
   print('hellow its static method is called. ')

Person.hellow()
