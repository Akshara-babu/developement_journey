#9. Create a class Laptop with a constructor that initializes brand and RAM size. Print the laptop specifications.

class laptop:

    def __init__(self,brand,RAMsize):

        self.brand=brand

        self.RAMsize=RAMsize

    def display(self):

        print(self.brand,self.RAMsize)

laptop_instance=laptop("lenovo",8)

laptop_instance.display()

