def get_int(prompt):
  while True:
    try:
       return int(input(prompt))
    except ValueError:
       pass
       print("x is not an integer")

def main():
   x = get_int("What's x? ")
   print(x)


main()