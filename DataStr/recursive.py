def printNumFive(num):
    print(num)

# printNumFive(5)
# To just use above function and a single print statement to 


# Question -: 1
# Factorial of the numbers
def factorial(n):
    if n == 1:
        return 1
    smallAnswer = factorial(n-1)
    # print(smallAnswer)
    answer = n*smallAnswer
    # print(answer)
    return answer


# print(factorial(5))


def power2(n):
    if(n==1):
        return 2

    smallAnswer = power2(n-1)

    answer  = 2*smallAnswer
    return  answer


# print(power2(5))


def sumOfNumbersTillN(n):
    if n==0:
        return 0

    return n+sumOfNumbersTillN(n-1)

# print(sumOfNumbersTillN(10))


def number_of_digits(n):
    if(n>=1 and n<=9):
        return 1

    elif(n==0):
        return 1
    
    smallNumber = int(n/10)
    print("small Number",smallNumber)
    smallAnswer = number_of_digits(smallNumber)
    print("small Answer",smallAnswer)

    answer = 1+smallAnswer
    print("Answer",answer)
    return answer


# number_of_digits(12345)


# Fibonicci Series

# 1,1,2,3,5,8

def fibonicci(n):
    if n==0:
        return 1
    
    if n==1:
        return 1

    return fibonicci(n-1)+fibonicci(n-2)

# print(fibonicci(5))


def factHead(n):
    if n==0:
        return 1

    smallAnswer = factHead(n-1)
    finalAnswer = n* smallAnswer
    return finalAnswer

# print(factHead(5))


def factTail(n,accumulator = 1):
    if(n==0):
        return accumulator

    accumulator = accumulator*n
    return factTail(n-1,accumulator)


# print(factTail(5))


# Print number 1 to N
# Print number N to 1

def print1ToN(n):
    if n<=0:
       return 

    print1ToN(n-1)

    print(n)
    
# print1ToN(5)  

def printnTo1(n):
    if n<=0:
        return 

    print(n)
    printnTo1(n-1)

# printnTo1(5)/


def count_to_n(n):
    # Your code here
    result = []
    if n<=0:
        return []
    
    smallAnswer = count_to_n(n-1)
    print("Small Answer",smallAnswer)
    result =  smallAnswer + [n]
    print("result",result)
    return result


# count_to_n(5)



# Sum of the digit of a number
def sumOfDigit(n):
    if(n>=0 and n<=9):
        return n

     

    smallAnswer =  int(n/10)
    print("small Answer",smallAnswer)
    result =  n%10 + sumOfDigit(smallAnswer)
    print("result",result)
    return result

sumOfDigit(12345)


# Power of a number with base and expontial

def powerOfBase(base,exp):
    if exp == 0:
        return 1

    result = powerOfBase(base,exp-1)
    return base*result

print(powerOfBase(2,8))