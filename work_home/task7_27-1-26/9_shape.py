""""
9. Write a program using match–case to check whether an entered shape is:
* "c" → Circle
* "r" → Rectangle
* "s" → Square

"""

shape=input("enter char:")

match shape:

    case "c":print("circle")

    case "r": print("rectangle")

    case "s": print("square")

    case _: print("errorr....")


