#Functiom to analyze a string
def analyze_string(s):

    #Check length of string
    print("Length of stringL",len(s))


    #Print string in reverse using slicing
    print("Reverse string:",s[::-1])

    #count vowels in string (case insensitive)
    vowels = "aeiou"
    count = 0

    for ch in s.lower():
        if ch in vowels:
            count +=1

    print("Number of vowels:",count) 

    #print each character with positive and negative index
    
    print("\nChracter with indexes:") 

    for i in range(len(s)):
        print("Character :",s[i],
              "Positive index:",i,
              "Negative index:",i-len(s))

     #Taking input from user
string = input("enter a string:")

    #Handling empty string case
if string == "":
        print("String is empty.")
else:
        analyze_string(string)
       