
# class name will always start with uppercase
# self keyword is used to point to  the current object attributes
# __init__ is python constructor,used basically for initialization
# constructor helps to initialize  the object of a class

class Student:
    school_name="XYS" #global variable this wil be accessed by class name
    # #common attributes and static attributes  can be given as global variables as this values will not be changed unlike others
    def __init__(self,name,age):  #name/age local variables
        print("This is a constructor")
        self.name=name
        self.age=age

    def display(self):
        print("Name is ",self.name)
        print("Age is ",self.age)
        print("School name is ",Student.school_name)


student1=Student("Ann",31)
student1.display()

student2=Student("Emma",23)
student2.display()



