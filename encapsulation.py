# data encapsulation
# data abstraction
# nameing convention
# name mangaling

class Student:
    def __init__(self, name, age):
        # self._name=name  # --> data convention
        self.__name = name  # private attribute  
        # self.__age = age    # private attribute
        self._age=age

    def get_name(self):     # -->encapsulation means the all useful data either it's int,char,str,float,fun() etc are
        return self.__name                                     # declared or define in a class is called encapsulation.

    # def set_name(self, name):    # name mangling in which python insert single _ with class name if double __ is used 
        # self.__name = name                          # with the instance name.

    def get_age(self):
        return self.__age            # Note:- abstraction is the concept of the other user uses main user classes 
                                          #  through api library then he doesn't know what is in define in class 
    def set_age(self, age):                    # and it is not necessary for the client user to know the code define in class.
        if age > 0:                                 
            self.__age = age
        else:
            print("Age must be positive.")
s1=Student('waseem',20)

s1._Student__name='Muhammad'  # name convention in which we use _ name of instance to show its private and escape to
print(s1._Student__name)          # change its value.

s1._Student__age=31
print(s1._Student__age)
            