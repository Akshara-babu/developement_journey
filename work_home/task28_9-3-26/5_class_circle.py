#5. Create a class Circle with a constructor that takes radius. Write a method to calculate the area of the circle.

class circle:

    def __init__(self,radius):

        self.radius=radius

    def area(self):
        area=3.14 * (self.radius**2)
        print(area)

area_of_circle=circle(9)
area_of_circle.area()