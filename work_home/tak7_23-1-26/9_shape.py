
#9. Write a program using match–case to check whether an entered shape is:
#* "c" → Circle
#* "r" → Rectangle
#* "s" → Square
shape_value=input("enter a shape value:")

match shape_value:

    case "c":print("circle")
    case "r":print("rectangle")
    case  "s":print("square")
    case _:print("error....")


