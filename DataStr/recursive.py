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
    print(smallAnswer)
    answer = n*smallAnswer
    print(answer)
    return answer


print(factorial(5))


def power2(n):
    if(n==1):
        return 2

    smallAnswer = power2(n-1)

    answer  = 2*smallAnswer
    return  answer


print(power2(5))


def sumOfNumbersTillN(n):
    if n==0:
        return 0

    return n+sumOfNumbersTillN(n-1)

print(sumOfNumbersTillN(10))

    