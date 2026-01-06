from OOPSConcepts.Multi_level_Inheritance.vehicle import Vehicle


class Bike(Vehicle):
    def __init__(self,model,year,brand):
        self.brand=brand
        super().__init__(model,year)
    def display(self):
        super().display()
        print("The brand is : ",self.brand)