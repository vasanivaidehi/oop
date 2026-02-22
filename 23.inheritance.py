#Create a base class Animal with an __init__ method that sets a name attribute, and a speak method that returns a generic sound.
#Create a derived class Dog that inherits from Animal.
#Override the speak method in the Dog class to return a specific "Woof!" sound.
#Create instances of both classes and call their speak methods to observe the different outputs. 

class Animal:
    def __init__(self,name):
        self.name=name

    def speak(self):
        return f"{self.name}generic sound"

class Dog(Animal):
    def speak(self):
        return f"{self.name}woof!"
    
Animal1=Animal("animal sound is ")
Dog1=Dog("dog says ")

print(Animal1.speak())
print(Dog1.speak())
