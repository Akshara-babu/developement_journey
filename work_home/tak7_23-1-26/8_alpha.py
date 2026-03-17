
#Create a program using match–case that accepts a grade (A, B, C, D, F) and prints the result message.

grade=input("enter grade: ")

match grade:

    case "A":print("excellent")
    case "B":print("good")
    case "C":print("average")
    case "D":print("below avg")
    case "E":print("failed")
    case _:print("error.....")




