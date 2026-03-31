# 8. Classes

class Avenger:
    def __init__(self,name,age,gender,power,weapon):
        self.name=name
        self.age=age
        self.gender=gender
        self.power=power
        self.weapon=weapon

    def is_leader(self):
        return self.name == "Captain America"

a = Avenger("Thor",1500,"M","Lightning","Hammer")
print(a.is_leader())
