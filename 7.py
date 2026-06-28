try:
    # Lambda function for square
    square = lambda x: x*x

    # Generate numbers from 1 to 20
    numbers = list(range(1, 21))

    # Store squares in list
    squares = [square(num) for num in numbers]

    print("Squares:", squares)

    # Print only even squares
    even_squares = [x for x in squares if x % 2 == 0]

    print("Even Squares:", even_squares)

except Exception as e:
    print("Error:", e)