class Car:
    pass

audi = Car()
bmw = Car()
print(type(audi))
print(audi)
print(bmw)
audi.windows = 6
print(audi.windows)
print(dir(bmw))

class Dog:
    ## Constructor
    def __init__(self,name,age):
        self.name = name
        self.age = age

# Create the Object
dog1 = Dog("Buddy",3)
print(dog1)
print(dog1.name)
print(dog1.age)

dog2 = Dog("Lucy",4)
print(dog2)
print(dog2.name)
print(dog2.age)

# define a class with instance methods 
class Dog:
    def __init__(self,name,age):
         self.name = name
         self.age = age

    def bark(self):
        print(f"{self.name} says woof")


dog1 = Dog("Buddy",3)
dog1.bark()
dog2 = Dog("Lucy",8)
dog2.bark()

### Modeling a Bank Account

### Define a class for bank account 
class bankAccount:
    def __init__(self,owner,balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self,amount):
        self.balance += amount
        print(f"{amount} is deposited. New Balance is {self.balance}")

    def withdraw(self,amount):
        if amount > self.balance:
            print("Insufficient funds!")
        else:
            self.balance-=amount
            print(f"{amount} is withdraw. New balance os {self.balance}")

    def get_balance(self):
        return self.balance


### Crate an account
account = bankAccount("Muskan",5000)
print(account.balance)
account.deposit(10000)
print(account.get_balance())
account.withdraw(300)

