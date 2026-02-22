#Define classes Car, Boat, and Plane, each with a unique move() method implementation.
#Create instances of each class.
#Store these instances in a list.
#Iterate through the list and call the move() method on each object.

class Car:
    def move(self):
        print("you can drive the car fast")

class Boat:
    def move(self):
        print("you can buy the new boat")

class Plane:
    def move(self):
        print("Plane?")

car1=Car()
boat1=Boat()
plane1=Plane()

for vehicle in[car1,boat1,plane1]:
    vehicle.move()

