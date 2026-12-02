import sys
l1 = []
print(sys.getsizeof(l1))

# Homogenous , only a single type allowed 

a=1
l1.append(1)
print(id(1))
print(id(a))
print(id(l1[0]))

import ctypes

class CustomList:
    def __init__(self):
         initialCapacity = 1
         self.capacity = initialCapacity
         self.size = 0
         self.array = self.__create_array(self.capacity)

    def __create_array(self, capacity):

        array = (capacity * ctypes.py_object)()

        for i in range(capacity):
            array[i] = None

        return array

    def __resize(self , new_capacity):
        new_array = self.__create_array(new_capacity) 
        for i in range(self.size):
            new_array[i] = self.array[i]

        self.array = new_array
        self.capacity = new_capacity



    def append(self,item):
        if(self.size==self.capacity):
            self.__resize(2*self.capacity)

        self.array[self.size] = item
        self.size += 1

    def pop(self):
        if(self.size==0):
            return "Empty List, IndexError:Pop from empty list"
        poped_item = self.array[self.size-1]
        self.size = self.size -1
        return poped_item

    def __len__(self):
        return self.size

    def __str__(self):
        output=''
        for i in range(self.size):
            output=output+str(self.array[i]) + ','
        return '['+output[:-1]+']'

    def __getitem__(self, key):
         if(key >=0 and key<self.size):
            return self.array[key]
         else:
             return "Index Error : Invalid index"


    def clear(self):
        self.size=0


    def insert(self, index, value):
        if index < 0 or index > self.size:
            raise IndexError("Index out of bounds")
        # Resize if array is full
        if self.size >= self.capacity:
            self.__resize(2 * self.capacity)
        print("\n--- INSERTION STARTED ---")
        print(f"Initial Array: {list(self.array)}")
        # Shift elements right
        for i in range(self.size, index, -1):
            print(f"\nMoving element from index {i-1} to index {i}")
            self.array[i] = self.array[i - 1]
            print(f"Array after shifting: {list(self.array)}")

        # Insert value
        self.array[index] = value
        print(f"\nAfter inserting {value}: {list(self.array)}")
        # Update size
        self.size += 1
        print(f"Updated size: {self.size}")
        print(f"Final Array: {list(self.array)[:self.size]}")

        return list(self.array)[:self.size]
    
    def findIndex(self,value):
        for i in range(self.size):
            if(self.array[i]== value):
                return i

    def remove(self,value):
        index = self.findIndex(value)
        for i in range(index,self.size-1,1):
            print(f"\nMoving element from index {i} to index {i+1}")
            self.array[i] = self.array[i+1]
            print(f"Array after shifting: {value}: {list(self.array)}")

        self.size = self.size-1
        print(f"Updated size: {self.size}")
        print(f"Final Array: {list(self.array)[:self.size]}")

     


myList = CustomList()
myList.append(1)
myList.append(2)
myList.append(3)
print(myList[0])
# myList.clear()
# print(myList)
myList.insert(1,70)
myList.remove(3)
print(myList)
