#3. Create a class Employee with a constructor that initializes employee name and salary. Display the employee details.

class employee():

    def __init__(self,name,salary):

        self.name=name
        self.salary=salary

    def display(self):
        print(self.name,self.salary)

employee_instance=employee("sujith",50000)
employee_instance.display()
