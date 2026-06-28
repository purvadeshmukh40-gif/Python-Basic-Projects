# Employee class
class Employee:

    def __init__(self, emp_id, name, details):
        self.emp_id = emp_id
        self.name = name
        self.details = details

    # Display employee details
    def show_details(self):
        print("ID:", self.emp_id)
        print("Name:", self.name)
        print("Department:", self.details[0])
        print("Salary:", self.details[1])
        print()


# Dictionary storing Employee objects
employees = {}

employees[101] = Employee(101, "Rahul", ("IT", 50000))
employees[102] = Employee(102, "Amit", ("HR", 45000))
employees[103] = Employee(103, "Priya", ("Finance", 60000))


# Display all employees
for emp in employees.values():
    emp.show_details()