#6. Create a class Person with a constructor that initializes name and city. Display the information.

class person:

    def __init__(self,name,city):

        self.name=name
        self.city=city

    def display(self):

        print(self.name,self.city)

person_instance=person("sona","mumbai")

person_instance.display()
