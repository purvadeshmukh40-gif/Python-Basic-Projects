#Student class
class Student:
    #Initialize student details
    def __init__(self,name,roll_no):
        self.name = name
        self.roll_no = roll_no
        self.marks_list = []

    #add marks to list
    def add_marks(self,mark):
     
       if mark < 0 or mark > 100:
         raise ValueError("Marks should be between 0 and 100")
       self.marks_list.append(mark)



    #Calculate average marks
    def get_average(self):
      if len(self.marks_list) > 0:
         return sum(self.marks_list) /len(self.marks_list)
      else:
          return 0 
      
    #Display student information
    def display_info(self):
       print("\nStudent Details")
       print("Name:",self.name)
       print("Roll No:",self.roll_no)
       print("Marks:",self.marks_list)
       print("Average:",self.get_average())


#Creting student object
try:
    name = input("Enter Student Name:")
    roll = int(input("enter roll number:"))

    student1 = Student(name,roll)

    #Taking marks input
    for i in range(5):
       mark = float(input("enter mark:"))
       student1.add_marks(mark)

    #Demostrating methods
    student1.display_info()
except ValueError:
   print("Invalid input,Enter correct values.")   
