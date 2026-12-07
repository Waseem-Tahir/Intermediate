# oop instanace
# oop instance mean object of a class.

class Person:
    def __init__(self,person_1stname,person_2ndname,person_age):
        self.person_frist_name=person_1stname
        self.person_second_name=person_2ndname
        self.person_age=person_age
    def full_name(self):
        return f'{self.person_frist_name} {self.person_second_name}' 
    def above_18(self):
        return self.person_age>18
p1=Person ('waseem',' tahir ',19)   # --> Person is class name
p2=Person('muhammad','maisum',18)
# print(p1.person_frist_name)
print(Person.full_name(p1))
print(Person.above_18(p1))   # --> above_18 is function name
print(Person.full_name(p2))  # --> p2 is instance
print(Person.above_18(p2))


l=["muhammad"]
list.append(l,'maisum')    # --> l is instance
print(l)


list.clear(l)  # -->  l is instance
print(l)