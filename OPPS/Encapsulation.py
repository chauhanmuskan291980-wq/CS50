# Encapsulation and Abstraction 
# Encapsulation and abstraction are two fundamental principles of object-Orintend Programming that help in desiging robust
# maintable and reuseable code. Encapsulation involves bunding data and methods that operate on the data within a single unit, 
# while abstraction involves hiding complex implementation details and exposing only the necessary features.

# Encapsulation--- is the concept of wrapping data (variable) and methods(functions) together as a single unit. 
# it restricts dirct access to some of the object's components, whicb is mean of preventing accidental
# interference and misuse of the data.

## Encapsulation with Gatter and Setter Methods
### Public, protected, private variables


# class Person:
#     def __init__(self,name,age,gender):
#         self.__name = name  ## Public Variables
#         self.__age = age    ## Public Variables
#         self.gender = gender

 



class Person:
    def __init__(self,name,age,gender):
        self._name = name  ## Public Variables
        self._age = age    ## Public Variables
        self.gender = gender
class Employee(Person):
    def __init__(self, name, age, gender):
        super().__init__(name, age, gender)

employee = Employee("Muskan",23,"Female")
print(employee._name)


# encapsulation with getter and setter
class Person:
    def __init__(self,name,age):
        self.__name = name
        self.__age = age


    # Getter methid for name
    def get_name(self):
        return self.__name

    # Setter method for name
    def get_age(self):
        return self.__age

    def set_name(self,name):
        self.__name = name

    def set_age(self,age):
        if age>0:
          self.__age = age
        else:
            print("Age cannot be negative.")


person = Person("Muskan",23)
# Access and modified privated variable using getter and setter
print(person.get_name())
print(person.get_age())
person.set_age(35)
print(person.get_age())
person.set_age(-5)


    