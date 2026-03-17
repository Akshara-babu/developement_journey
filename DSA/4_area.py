
class shape:

    def area(self,*args):

        if len(args)==1:

            r=args[0]

            print("area of circle",3.14*(r**2))

        elif len(args)==2:

            l=args[0]
            b=args[1]

            print("area of rectangle",l*b)

        elif len(args)==3:

            l=args[0]
            b=args[1]
            h=args[2]

            print("area of cuboid",l*b*h)

sh=shape()
sh.area(10)
sh.area(5,8)
sh.area(10,12,14) 



