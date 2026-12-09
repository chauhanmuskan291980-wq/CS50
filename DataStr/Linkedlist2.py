# Middle of the LinkedList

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
print(findLength(head))
def findMiddle(head):
    temp = head
    count = 0
    length = findLength(head)//2
    while(count<length):
        temp = temp.next
        count +=1
    return temp.data

middleOfTheLinkedList = findMiddle(head)
print(middleOfTheLinkedList)


def findMiddleByUsingTwoPointer(head):
    if (head is None or head.next is None):
        return head
    slow = head
    fast = head

    while(fast!=None and fast.next!=None):
        slow = slow.next
        fast = fast.next.next
    return slow.data

middleByTwoPointer = findMiddleByUsingTwoPointer(head)
print(middleByTwoPointer)
