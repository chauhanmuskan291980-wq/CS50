import statistics
mean = statistics.mean([100,90])
print(mean)

# Command-line arguments 

import sys
try:
    print(sys.argv[1])
except IndexError:
    print("Too few arguments")


if len(sys.argv) < 2:
    print("Too few arguments")
elif len(sys.argv) > 2:
    print("Too many arguments")
else:
    print("hello , my name is",sys.argv[3])


for arg in sys.argv[1:]:
    print("hello , my name is",arg)

