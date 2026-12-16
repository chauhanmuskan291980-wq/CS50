# Write a program to check if array is sorted? 
array=[1,2,3,4,5]

def checkSorted(array):
    if (len(array)==0 or len(array)==1):
        return True

     
    if(array[0] < array[1]):
        return checkSorted(array[1:])
    else:
        return False


print(checkSorted(array))



# Sum of an array using Recursion.
def sumArray(array):
    if(len(array)==1):
        return array[0]

    answer = array[0] + sumArray(array[1:])
    return answer

print(sumArray(array))


def tailSumArray(array,accumulator=0):
    if(len(array)==0):
        return accumulator

    accumulator += array[0]
    print(array[0])
    return tailSumArray(array[1:],accumulator)

print(tailSumArray([12,3,4,5]))