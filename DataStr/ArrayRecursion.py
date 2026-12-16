# Write a program to check if array is sorted? 
array=[1,2,3,4,5]

def checkSorted(array):
    if (len(array)==0 or len(array)==1):
        return True

    ans = checkSorted(array[1:])
    if(array[0] < array[1]):
        return ans
    else:
        return False


print(checkSorted(array))