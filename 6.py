import random
import math

try:

    numbers = set()

    # Taking 10 numbers input
    for i in range(10):
        num = int(input("Enter number: "))
        numbers.add(num)

    print("Unique numbers:", numbers)

    # Convert set to tuple
    num_tuple = tuple(numbers)

    print("Tuple:", num_tuple)


    # Pick 3 random numbers
    if len(num_tuple) >= 3:
        print("Random numbers:",
              random.sample(num_tuple, 3))
    else:
        print("Not enough unique numbers")


    # Square root of sum
    total = sum(num_tuple)

    print("Square root of sum:",
          math.sqrt(total))


except ValueError:
    print("Error: Enter only numbers")

except Exception as e:
    print("Unexpected error:", e)