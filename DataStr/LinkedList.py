class Node:
    def __init__(self, value):
        self.data = value
        self.next = None


def print_LL(head):
    while head is not None:
        print(head.data, end="->")
        head = head.next
    print("None")


def take_input_batter():
    value = int(input("Enter the value of the Node: "))

    head = None
    tail = None

    while value != -1:
        newNode = Node(value)

        if head is None:
            head = newNode
            tail = newNode
        else:
            tail.next = newNode
            tail = newNode

        value = int(input("Enter the value of the Node: "))

    return head


def findLength(head):
    count = 0
    temp = head

    while temp is not None:
        temp = temp.next
        count += 1

    return count


head = take_input_batter()
print_LL(head)
def insert_at_head(head,data):
    newNode = Node(data)
    newNode.next = head
    head = newNode
    return head

head = insert_at_head(head,100)
print_LL(head)


def insert_at_tail(head,data):
        newNode = Node(data)
        if(head is None):
            return newNode

        temp = head
        while(temp.next != None):
            temp = temp.next

        temp.next = newNode
        return head

def insert_at_between(head,data,index):
    newNode = Node(data)
    if index <0:
        return head
    if index == 0:
        insert_at_head(head,data)
    
    count = 0
    temp = head
    while(count<index-1 and temp is not None):
        temp = temp.next
        count = count+1
    if temp is None:
        return head

    

    newNode.next = temp.next
    temp.next = newNode
    return head

def delete_at_head(head):
    if head is None:
        return None
    head = head.next
    return head

def delete_at_tail(head):
    if (head is None or head.next is None):
        return None
    
    temp = head
    while(temp.next.next!=None):
        temp = temp.next

    temp.next = None
    return head

def delete_at_index(head,index):
    if head is None or index < 0:
        return head

    if index == 0:
        return delete_at_head(head)

    temp = head
    count = 0

    while count< index-1 and temp is not None:
        temp = temp.next
        count += 1

    if temp is None or temp.next is None:
        return None

    temp.next = temp.next.next
    return head

def delete_node_by_itsValue(head,value):
    if head is None :
        return head

    
    index = find_the_Value(head,value=value)

    if index is None:
        return head

    if index == 0:
        return delete_at_head(head)

    temp = head
    count = 0


    while count<index-1:
        temp = temp.next
        count = count+1

    if temp is None or temp.next is None:
        return  None

    temp.next = temp.next.next
    return head
    

    



def find_the_Value(head, value):
    count = 0
    temp = head

    while temp is not None:
        if temp.data == value:
            return count

        count += 1
        temp = temp.next

    return None

def find_by_index(head,index):
    count = 0
    temp = head
    while temp is not None:
        if(count==index):
            return temp.data
        count = count+1
        temp=temp.next
    return None

def updateNode(head,valToUpdate , index):
    count = 0
    temp = head
    if temp is None:
        return None
    
    while(count!=index-1):
        temp =  temp.next
        count+=1
    temp.data = valToUpdate
    return head
    


 



tail = insert_at_tail(head,100)
print_LL(tail)

insert = insert_at_between(head,200,3)
print_LL(insert)

delete = delete_at_head(head)
print_LL(delete)

deleteTail = delete_at_tail(head)
print_LL(deleteTail)

deleteAtIndex = delete_at_index(head,3)
print_LL(deleteAtIndex)

value = find_the_Value(head,3)
print(value)

deleteNodeByUsingValue = delete_node_by_itsValue(head,3)
print_LL(deleteNodeByUsingValue)

updatedLinkedList = updateNode(head,6,3)
print_LL(updatedLinkedList)




# newHead = take_input_batter()

# length = findLength(newHead)

# print("Length:", length)
# print_LL(newHead)


# Create
# Insert
# Delete
# Search
# Traverse / Dispaly

class Node:
    def __init__(self,data):
         self.data = data
         self.next = None


class LinkedList:
    def __init__(self):
         self.head = None

    def insertAtHead(self,data):
        pass

    def insertAtIndex(self,data,index):
        pass

    def updateAtIndex(self,valToUpdate,index):
        pass

    def printLL(self):
        pass
    