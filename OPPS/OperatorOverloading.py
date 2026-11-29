### Common Operator Overloading Magic Methods
# __add__(self,other):Adds two objects using the + operator.
#__sub__(self,other):subtracts two objects using the - operator.
#__mul__(self,other):Multiples two objects using the * operator.
#__truediv__(self,other):Divides two objects using the / operator.
#__eq__(self,other):Check of two objects are equal using the == operator.
# __lt__(self,other):Check of one object is less than another using the < operator.
# __gt__(self,other): Geater than
### 
class Vector:
    def __init__(self,x,y):
         self.x=x
         self.y=y

    def __add__(self, other):
          return Vector(self.x+other.x,self.y+other.y)

    def __sub__(self,other):
         return Vector(self.x-other.x,self.y-other.y)

    def __mul__(self, other):
          return Vector(self.x*other, self.y*other)
    
    def __eq__(self,  other):
        return self.x==other.x and self.y == other.y

    def __repr__(self):
          return f'Vector ({self.x} , {self.y})'


v1 = Vector(2,3)
v2 = Vector(4,5)

print(v1+v2)
print(v1-v2)
print(v1*3)
print(v1==v2)
# print
print(repr(v1))


class ComplexNumber:
    def __init__(self,real,img):
        self.real = real
        self.img = img

    def __add__(self,other):
         return ComplexNumber(self.real+other.real , self.img+other.img)

    def __sub__(self,other):
         return ComplexNumber(self.real-other.real , self.img-other.img)

    def __mul__(self, other):
        real_part = self.real*other.real - self.img * other.img
        img_part = self.real*other.img + self.img*other.real
        return ComplexNumber(real_part,img_part)

    def __eq__(self, other):
        z1 = (self.real * self.real + self.img*self.img)**0.5
        z2 = (other.real*other.real+other.img*other.img)**0.5
        return z1==z2

    def __repr__(self):
          return f"{self.real} + {self.img}i"


c1 = ComplexNumber(3,4)
c2 = ComplexNumber(9,7)

print(c1+c2)
print(c1-c2)
print(c1*c2)
print(c1==c2)
