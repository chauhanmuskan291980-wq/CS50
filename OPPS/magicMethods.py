#### Magic Methods
# Megic methods are perdefined methods in python that you can override
# to change the behavior of your objectts.Some common magic methods includes:
# __ init __ :Initializes a new instance of a class.
# __str__ : Returns a string representation of an object.
#__repr__:Return an offical string representation of an object.
#__len__: Returns the Length of an object.
#__getitem__: Gets an item from a container.
#__setitem__:Sets an item in a container.

class Person:
    pass

person = Person()
print(dir(person))

## Basic Method
class Person:
    def __init__(self,name,age):
        self.name = name
        self.age = age


    def __str__(self):
        return  f"{self.name},{self.age} years old"

    def __repr__(self):
        return f"Person(name={self.name} ,age = {self.age})"

    
person = Person("Muskan",65)
print(person)
print(repr(person))



class ShoppingCart:
    def __init__(self, items):
        self.items = items

    def __len__(self):
            return len(self.items)
    
    def __getitem__(self, index):
        return self.items[index]

    def __setitem__(self, index, value):
        self.items[index] = value


cart = ShoppingCart(["Laptop", "Mouse", "Keyboard"])

print(cart[0])  # Laptop

cart[0] = "Monitor"

print(cart[0])  # Monitor