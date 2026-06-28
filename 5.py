def student_database():

    students = {}

    while True:

        print("\n1. Add Student")
        print("2. Search Student")
        print("3. Display All Students")
        print("4. Exit")

        try:
            choice = int(input("Enter choice: "))

            if choice == 1:

                roll = int(input("Enter roll number: "))
                name = input("Enter name: ")
                age = int(input("Enter age: "))
                city = input("Enter city: ")

                students.update({
                    roll: {
                        "name": name,
                        "age": age,
                        "city": city
                    }
                })

                print("Student added successfully")


            elif choice == 2:

                roll = int(input("Enter roll number to search: "))

                student = students.get(roll)

                if student:
                    print(student)
                else:
                    print("Student not found")


            elif choice == 3:

                print("All Students:")

                for roll, data in students.items():
                    print(roll, data)


            elif choice == 4:
                print("Exit")
                break

            else:
                print("Invalid choice")


        except ValueError:
            print("Please enter valid input")


student_database()

