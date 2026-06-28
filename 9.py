import math

try:

    sentence = input("Enter a sentence: ")

    # Convert sentence into words set
    words = set(sentence.split())

    # Sort unique words
    unique_words = sorted(words)

    print("Unique words:")
    print(unique_words)

    # Square of total unique words
    result = math.pow(len(unique_words), 2)

    print("Square of unique words:", result)


except Exception as e:
    print("Error:", e)