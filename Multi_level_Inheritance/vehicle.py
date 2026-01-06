#parent class with attribute model and year


class Vehicle:
    def __init__(self,model,year): #this is constructor to initialize values
        self.model=model
        self.year=year

    def display(self):
        print("The model is : ",self.model)
        print("The year is : ",self.year)
