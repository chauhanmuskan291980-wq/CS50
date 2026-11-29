class Error(Exception):
    pass

class dobExecption(Error):
    pass



year = int(input("Enter the Date of Birth"))
age = 2024-year
try:
    if age<=30 and age>=20:
        print("The age is valid so you can apply for the exam")
    else:
        raise dobExecption
except dobExecption:
    print("Sorry , your age is not under the limit")