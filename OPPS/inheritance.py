# Inhertance in python 
# Inhertance in s fundamental concept in Object-oritented Programming (OOP) that allows a class to 
# inherit attributes and methods from another class.
# This lesson covers single inheritance and multiple inheritance demonstrating
#  how to create and use them in python.

# Inheritance 
# Parent Class
class Car:
    def __init__(self,windows,doors,enginetype):
        self.windows = windows
        self.doors = doors
        self.enginetype = enginetype

    def drive(self):
        print(f"The person will drive the {self.enginetype} car")


car1 = Car(4,5,'petrol')
print(car1.drive())

class Tesla(Car):
    def __init__(self, windows, doors, enginetype,is_selfDriving):
        super().__init__(windows, doors, enginetype)
        self.is_selfDriving = is_selfDriving

    def selfDriving(self):
        print(f"Tesla supports self Driving {self.is_selfDriving}")


Tesla1 = Tesla(4,5,"electric","Yes")
Tesla1.selfDriving()
Tesla1.drive()

### Mutliple Inheritance
### When a class inherits from more than one base class.
class Animal:
    def __init__(self,name):
        self.name = name

    def speak(self):
        print("Subclass must implement this method")

# Base Class 2
class Pet:
    def __init__(self,owner):
         self.owner = owner

### Derived class:
class Dog(Animal,Pet):
    def __init__(self, name,owner):
         Animal.__init__(self,name)
         Pet.__init__(self,owner)

    def speak(self):
        return f"{self.name} say woof"


### Created an Object 
dog = Dog("Buddy","Krish")
ani = Animal("Buddy")
print(dog.speak())
print(f"Owner:{dog.owner}")
ani.speak()