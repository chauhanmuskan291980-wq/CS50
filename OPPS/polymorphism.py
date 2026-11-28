# Polymorphism
# Ploynorphism is a core concept in Object-Orinted Programming (OOP)
# that allows objects of different classess to be treated as object 
# of a common supperclass. It provides a way to perform a single 
# action in different forms.Polymorphism is typically achieved 
# through method overriding and interfaces.



# Method Overriding 
# Method Overriding allows a childs class to provides a specfic implementation of a 
# method that is already defined in its parent class.

##Base Class
class Animal:
    def speak(self):
        return "Sound of the animal...."

### Derived Class 1
class Dog(Animal):
    def speak(self):
        return "Woof!"

### Derived class 2
class Cat(Animal):
    def speak(self):
        return "Meow!"

### Function that demostrates polymorphism
def animal_speak(animal):
    print(animal.speak())

dog = Dog()
cat = Cat()
print(dog.speak())
print(cat.speak())
animal_speak(dog)

### Polymorphism with function and Method
### Base class
class Shape:
    def area(self):
        return "The area of the figure"

### Derived Class 1
class Rectangle(Shape):
    def __init__(self,width,height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

## Derived Class 2
class Circle(Shape):
    def __init__(self,radius):
        self.radius = radius

    def area(self):
        return 3.14*self.radius*self.radius

### Function that demonstrates polymorphism

def print_area(shape):
    print(f"The area is {shape.area()}")

rectangle = Rectangle(4,5)
circle = Circle(3)

print_area(rectangle)
print_area(circle)



## Polymorphism with Abstract Base Cladd 
# Abstract Base Classes (ABCs) are used to define common methods for a group of related objects.
# They can enforce that derived classes implement particular methods , promoting consistency 
# across different implementations.

from abc import ABC , abstractmethod
### Define an abstract class
class Vehicle(ABC):
    @abstractmethod
    def start_engine(self):
        pass

## Derived  class 1
class Car(Vehicle):
    def start_engine(self):
        return "Car Enginer started"

## Dervied Class 2
class Motorcycle(Vehicle):
    def start_engine(self):
        return "Motorcycle enginer started"

def start_vehicle(Vehicle):
    print(Vehicle.start_engine())

## Create Objects of CAR and Motorcycle
car = Car()
motorcycle = Motorcycle()
start_vehicle(car)


#### Conclusion ---> Polymorphism is a powerful feature of OOP that allows for 
# flexibility and integration in code design. It enables a single function to 
# handle objects of different classes, each with its own implementation of a method.
# By understanding and applying ploymorphism , you can create more extensible 
# and maintainable object-oriented programs.
