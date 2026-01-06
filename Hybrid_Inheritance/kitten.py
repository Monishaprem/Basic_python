from OOPSConcepts.Hybrid_Inheritance.animal import Animal
from OOPSConcepts.Hybrid_Inheritance.cat import Cat
from OOPSConcepts.Hybrid_Inheritance.cat1 import Cat1


class Kitten(Cat,Cat1):
    def kitten_sound(self):
        super().cat_sound()
        print("Kitten sound")
kitten = Kitten()
kitten.kitten_sound()
#kitten.cat_sound()
#kitten.sound()


