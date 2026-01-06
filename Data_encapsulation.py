class Person:
    def __init__(self,name,age,password):
        self.name = name #public visibility mode
        self._age = age #Protected
        self.__password = password #private
    def set_password(self,password): #for updating data
        self._password = password

    def get_password(self):
        return self._password  #for retiving data
