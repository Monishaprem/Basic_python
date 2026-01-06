#child class
from SingleInheritance.vehicle import Vehicle


class Car(Vehicle):
    def __init__(self,color,mileage,model,year):
        super().__init__(model,year) #to acquire something from parent class ,here from vehicle class
        self.color=color
        self.mileage=mileage

    def display(self): #function overriding ,same function is present in child class as well ( polymorphism concept )
        super().display() #this calls display function from the parent class executes that first and then executes the rest of the code
        print("The color is :",self.color)
        print("Mileage is: ",self.mileage)

car1=Car("blue",12000,"ZSEV",2024)
car1.display()