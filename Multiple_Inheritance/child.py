from OOPSConcepts.Multiple_Inheritance.father import Father
from OOPSConcepts.Multiple_Inheritance.mother import Mother


class Child(Father,Mother):
    def skills(self):
        super().skills()
        print("Child paints well !")

child = Child()
child.skills()

#here child.skills() function executes the super class first ,
# lets say here we have skills() function in both parent classes like father and mother parents classes .
# if mother class executes first, then when father class is executes the previous class results is overridden . ( polymorphism )
#which parent class is executed first here is not defined , random pick happens

