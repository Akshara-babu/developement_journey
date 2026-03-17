"""
class Animal:

    color:str
    size:str
    sound:str

    def walk(self):

        print("animal walk method")

    def jump(self):

        print("animal jump method")

cat_instance=Animal()
cat_instance.walk()

dog_instance=Animal()
dog_instance.jump()
"""
#________________________________________________________

class Student:

    # name:str
    # course:str
    # roll:int

    def __init__(self,name,course,roll):

        self.name=name
        self.course=course
        self.roll=roll

    def display(self):
        print(self.name,self.course,self.roll)


student_instance=Student("akshara","data science",10)   #constructor  ullond value paass cheyyaam
student_instance.display()


student_instance2=Student("sona","datascience",20)
student_instance2.display()

student_instance3=Student("nrithi","django",8)
student_instance3.display()

#______________________________________________________

