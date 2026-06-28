#Program to count vowels using loop

text = input("Enter a string:")

vowels ="aeiouAEIOU"
count = 0

for char in text:
    if char in vowels:
        count += 1
print("total vowels:",count)

#function to analyze string 

def analyze_string(text):
    vowels = "aeiouAEIOU"
    vowel_count =0

    for char in text:
        if char in vowels:
            vowel_count += 1
            print("String:",text)
            print("Legth:",len(text))
            print("Vowels:",vowel_count)

name = input("Enter a String:")
analyze_string(name)