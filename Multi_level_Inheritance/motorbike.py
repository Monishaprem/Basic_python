from OOPSConcepts.Multi_level_Inheritance.bike import Bike


class Motorbike(Bike):
    def __init__(self,model,year,brand,color):
        super().__init__(model,year,brand)
        self.color=color

    def display(self):
        super().display()
        print("The motorbike color is : ",self.color)

motorbike=Motorbike("CBR",1994,"Yamaha","Black")
motorbike.display()