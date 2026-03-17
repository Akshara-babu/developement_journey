#2. Create a class Rectangle with a constructor that takes length and width. Write a method to calculate the area of the rectangle.

#area=length*width

class Rectangle:

    def __init__(self,length,width):
       
       self.length=length
       self.width=width

    def area(self):

        area=self.length*self.width

        return area

rectangle_instance=Rectangle(10,2)

print(rectangle_instance.area())

       