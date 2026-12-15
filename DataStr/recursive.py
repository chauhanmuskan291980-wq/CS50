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


number_of_digits(12345)

