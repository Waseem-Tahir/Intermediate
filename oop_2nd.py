# oop 2nd exercise
# class varieble for circle , find area ,find circumference
class Circle:
    pi=3.14
    def __init__(self,radius):
        self.radius=radius
    def find_circumference(self):
        circumfe=2*Circle.pi*self.radius
        return circumfe
    def find_area(self):
        area=Circle.pi*self.radius**2
        return area
c1=Circle(4)
c3=Circle(6)
print(Circle.find_circumference(c1))
print(Circle.find_circumference(c3))
print(Circle.find_area(c3))
    