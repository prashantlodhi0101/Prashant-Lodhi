'''Q2. Create Abstract class Vehicle with: (4 Marks)
• Abstract methods: start(), stop(), fuel_type()
Create 3 child classes:
• Car ® 'Car started' / 'Petrol'
• Bike ® 'Bike started' / 'Petrol'
• Tesla ® 'Tesla started' / 'Electric'
Create objects and call all methods.'''

from abc import ABC, abstractmethod
class Vehicle(ABC):
    def start(self):
        pass
    def stop(self):
        pass
    def fuel_type(self):
        pass

class Car(Vehicle):
    def Car_Started(self):
        print("Car is run by Petrol")

class Bike(Vehicle):
    def Bike_Started(self):
        print("Bike is run by Petrol")

class Tesla(Vehicle):
    def Tesla_Started(self):
        print("Tesla is an electric car!")

c = Car()
c.Car_Started()

b = Bike()
b.Bike_Started()

t = Tesla()
t.Tesla_Started()