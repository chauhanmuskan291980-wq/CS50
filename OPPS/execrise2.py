'''
Create a Python class named Calculator with the following specifications:

    Constructor Method (__init__): Initializes two attributes, num1 and num2.

    Method add: Takes no arguments and returns the sum of num1 and num2.

    Method subtract: Takes no arguments and returns the result of subtracting num2 from num1.

    Method multiply: Takes a single argument factor and returns the product of num1 and factor.

    Method divide: Takes a single argument divisor and returns the result of dividing num1 by divisor. If divisor is zero, print an error message and return None.
'''

class Calculator:
    def __init__(self,num1,num2):
         self.num1 = num1
         self.num2 = num2

    def add(self):
         return self.num1+self.num2

    def sub(self):
         return self.num1-self.num2

    def mult(self,factor):
         return factor*self.num1

    def divide(self,divisor):
        if (divisor==0):
            print("Error: Cannot divide by zero")
            return None
        return self.num1 / divisor



calculator = Calculator(10,5)
print("Addition Result:",calculator.add())
print("Subtraction Result:",calculator.sub())
print("Multiplcation Result:",calculator.mult(3))
print("Division Result:",calculator.divide(2))
try:
    print("Division Result:",calculator.divide(0))
except ZeroDivisionError as e:
    print("Division Result:",e)