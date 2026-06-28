import math
import random
from datetime import datetime


history = {}


# Basic arithmetic function
def arithmetic():
    try:
        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))

        print("1.Add 2.Subtract 3.Multiply 4.Divide")

        choice = int(input("Choice: "))

        if choice == 1:
            return a+b

        elif choice == 2:
            return a-b

        elif choice == 3:
            return a*b

        elif choice == 4:
            return a/b

    except ZeroDivisionError:
        print("Cannot divide by zero")

    except ValueError:
        print("Invalid input")


while True:

    print("\n1. Basic Arithmetic")
    print("2. Scientific Calculation")
    print("3. Generate Random Numbers")
    print("4. Store Result")
    print("5. View History")
    print("6. Exit")


    try:

        option = int(input("Enter option: "))


        if option == 1:

            result = arithmetic()
            print("Result:", result)


        elif option == 2:

            num = float(input("Enter number: "))
            print("Square root:", math.sqrt(num))


        elif option == 3:

            print(random.randint(1,100))


        elif option == 4:

            data = input("Enter result to store: ")

            time = str(datetime.now())

            history[time] = data

            print("Saved")


        elif option == 5:

            print(history)


        elif option == 6:

            print("Exit")
            break


    except Exception as e:
        print("Error:", e)