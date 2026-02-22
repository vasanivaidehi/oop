#Create a base class Animal and several derived classes (Dog, Cat) that override a common method speak(). 
# Then, use a function to call this method polymorphically on different animal objects. 
#Task:
#Define a class Animal with a method speak() that returns a generic sound.
#Define child classes Dog and Cat that inherit from Animal and override the speak() method with their specific sounds.
#Create a function make_animal_speak() that takes an Animal object as an argument and calls its speak() method.
#Instantiate objects of both Dog and Cat and pass them to the function


class Animal:
    def __init__(self,name):
        self.name=name

    def speak(self):
        return f"{self.name} generic sound."

class Dog(Animal): 
    def speak(self):
        return f"{self.name} woof!"

class Cat(Animal):
    def speak(self):
        return f"{self.name} meow"

def make_animal_speak(Animal): 
    print(Animal.speak())

Dog1=Dog("dog sound is")
Cat1=Cat("cat sound is")

make_animal_speak(Dog1)
make_animal_speak(Cat1)




