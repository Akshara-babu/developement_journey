
class Shape:

    def area (self):

        print("calculate area of shape")

class Square(Shape):

    def __init__(self,side):

        self.side=side

    def area(self):

        print("area of square",self.side**2)

square_instance=Square(4)

square_instance.area()

#________________________________________________________

class Shape:

    def area(self):

        print("calulate area of the shape")

class Rectangle(Shape):

    def __init__(self,l,b):

        self.l=l
        self.b=b

    def area(self):

        print("calculate area of rectangle",self.l*self.b)

rectangle_instance=Rectangle(10,6)

rectangle_instance.area()