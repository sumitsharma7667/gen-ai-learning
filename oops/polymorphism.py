'''
## polymorphism in python
class animal:
    def speek(self):
        print("Animal is speaking")

class dog(animal):
    def speek(self):
        print("Dog is barking")

class cat(animal):
    def speek(self):
        print("Cat is meowing")

dog_object = dog()
cat_object = cat()
print("Dog object:")
dog_object.speek()
print("Cat object:")
cat_object.speek()
'''

'''
## polymorphism with with abstract classes
from abc import ABC, abstractmethod
class vehicle(ABC):
    @abstractmethod
    def start(self):
        pass
class car(vehicle):
    def start(self):
        print("Car is starting")
class bike(vehicle):
    def start(self):
        print("Bike is starting")

class truck(vehicle):
   pass

def start_vehicle(vehicle):
    vehicle.start() 

car_object = car()
bike_object = bike()

start_vehicle(car_object)
start_vehicle(bike_object)
truck_object = truck()  # This will raise an error since truck does not implement the abstract method
start_vehicle(truck_object)  # This will raise an error since truck does not implement the abstract method
'''