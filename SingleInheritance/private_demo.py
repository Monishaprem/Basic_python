class People:
    def __init__(self):
        self.__name = 'People'
    def get_name(self):
        return self.__name
    def set_name(self,new_name):
        self.__name = new_name


people1 = People()
people1.set_name('People') #encapsulation used in private variables to access pr
print(people1.get_name())