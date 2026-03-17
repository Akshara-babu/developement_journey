#1. Create a class Student with a constructor that initializes name and age. Create an object and display the details.

class student:

    def __init__(self,name,age):

        self.name=name
        self.age=age

    def display(self):

        print(self.name,self.age)

student_instance=student("akshara",24)
student_instance.display()




