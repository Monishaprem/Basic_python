#parent class with attribute model and year
#had

class Vehicle:
    def __init__(self,model,year):
        self.model=model
        self.year=year

    def display(self):
        print("The model is : ",self.model)
        print("The year is : ",self.year)
