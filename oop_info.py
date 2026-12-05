# oop_info.
class P:        # --> capital P identify class name
    def __init__(self,firstname,secondname,age): # --> __init__ direct fetch the obj values in the parameter.
        self.first_name=firstname   
        self.second_name=secondname
        self.person_age=age
obj1=P('Waseem',' Tahir',20)           # --> obj1 callsify object.
obj2=P('Muhammad',' Maisum ',21)
print(obj1.first_name)
print(obj2.first_name,obj2.second_name)

