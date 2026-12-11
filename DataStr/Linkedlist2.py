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

# middleOfTheLinkedList = findMiddle(head)
# print(middleOfTheLinkedList)


def findMiddleByUsingTwoPointer(head):
    if (head is None or head.next is None):
        return head
    slow = head
    fast = head

    while(fast!=None and fast.next!=None):
        slow = slow.next
        fast = fast.next.next
    return slow.data

# middleByTwoPointer = findMiddleByUsingTwoPointer(head)
# print(middleByTwoPointer)



def MargeTwoSortedLinkedList(head1,head2):
    if head1 is None:
         return head2

    if head2 is None:
        return head1

    finalHead = None
    finalTail = None

    while head1 is not None and head2 is not None:
        if(head1.data < head2.data):
            if(finalHead == None):
                finalHead = head1
                finalTail = head1

            else:
                finalTail.next = head1
                finalTail = head1
            head1 = head1.next

        else:
            if(finalHead == None):
                finalHead = head2
                finalTail = head2
            else:
                finalTail.next = head2
                finalTail = head2
            head2 = head2.next

    if head1 is None:
        finalTail.next = head2

    if head2 is None:
        finalTail.next = head1

    return finalHead
     





    
# head1 = take_input_batter()
# head2 = take_input_batter()
# print_LL(MargeTwoSortedLinkedList(head1,head2))



def reverseLinkedList(head):
    prev = None
    current = head

    while(current!=None):
        nextItem = current.next
        current.next = prev
        prev = current
        current = nextItem
    return prev


headToReverse = take_input_batter()
print_LL(reverseLinkedList(headToReverse))