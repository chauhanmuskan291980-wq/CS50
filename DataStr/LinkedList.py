# Create a Node of LL
class Node:
    def __init__(self,value):
         self.data = value
         self.next = None

def print_LL(head):
    while(head!=None):
        print(head.data,end="->")
        head = head.next 

    return 

def take_input():
    value = int(input("Enter the value of the Node :--"))
    head = None
    while(value!=-1):
        newNode = Node(value=value)
        if(head==None):
            head = newNode
        else:
            temp = head
            while(temp.next!=None):
                temp =  temp.next
            temp.next = newNode
        
        value = int(input("Enter the value of Node :--"))

    return  head


def take_input_batter():
    value = int(input("Enter the value of the Node :-"))
    head = None
    tail = None
    while(value!=-1):
        newNode = Node(value=value)
        if(head==None):
            head = newNode
            tail = newNode
        else:
            tail.next = newNode
            tail = newNode
        value = int(input("Enter the value of Node :-"))

    return  head






# first = Node(1)
# second = Node(2)
# third = Node(3)

# print(id(first),id(second),id(third))
# first.next = second
# second.next = third

# head = first

# print_LL(head)

# newHead = take_input()
newTail = take_input_batter()
# print_LL(newHead)
print_LL(newTail)