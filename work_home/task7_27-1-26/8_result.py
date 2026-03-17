
grade=input("enter result:")

match grade:

    case"A":print("excellent")
    case"B":print("good")
    case"C":print("average")
    case"D":print("below avg")
    case"E":print("failed")
    case _:print("error..")