#Define an abstract class Animal with an abstract method make_sound(). 
# Create subclasses Dog and Cat that implement this method. 

from abc import ABC, abstractmethod

class Animal(ABC):
    @abstractmethod
    def make_sound(self):
        pass 

class Dog(Animal):
    def make_sound(self):
        print("Woof Woof")

class Cat(Animal):
    def make_sound(self):
        print("Meow")

dog = Dog()
cat = Cat()

dog.make_sound()  
cat.make_sound()  


