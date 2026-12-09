# oop instance  # --> class object or instance.
# class instance # --> class instance mean class attribute or class object.

class Round:
    pla_count=0   # --> class attribute/object is declare by this method.
    def __init__(self,name,distance):
        Round.pla_count +=1  # class attribute/varieble and it is access by this method.
        self.name=name
        self.distance=distance
    @classmethod  # --> class decorator is defined by this way.
    def count(cls):  # --> cls is used to access class . cls is not to nessary write any thing you write
        return f"the func is call {cls.pla_count} { cls.__name__} times."    # but conventional we use cls.
p1=Round("Mars",50000)
p2=Round("Earth",45000)
print(p1.count())  # it show 2 time because it check class decorator but by conventional we use class name
                      #                                       of class Round.

print(Round.count())