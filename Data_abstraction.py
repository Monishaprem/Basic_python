from abc import ABC, abstractmethod


class Animal(ABC): #default class ABC
    @abstractmethod
    def eat(self):
        pass
    def eat(self):
        print("Animal eats")

class Cat(Animal):
    def sound(self):
        print("Cat eats")

cat1=Cat()
cat1.eat()
cat1.sound()

