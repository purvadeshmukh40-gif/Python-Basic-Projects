#Functions to manage student marks

def manage_marks():

    marks = []

    try:
        #taking 5 subject marks input
        for i in range(5):
          mark = float(input("Enter marks of subject" + str(i+1) + ":"))  
          marks.append(mark)

         #Display marks list
        print("\nMarks:",marks)

         #Calculate average
        average = sum(marks)/len(marks)

        print("Average marks:",average)

         #find highest and lowest marks
        print("Highest marks:",max(marks))
        print("Lowest marks:",(marks))

         #sort marks in descending order
        marks.sort(reverse=True)

        print("Marks in desceding order:",marks)

         #Handling invalid input
    except ValueError:
     print("Error: Please enter only numeric values.")

      #Calling function
manage_marks()  
