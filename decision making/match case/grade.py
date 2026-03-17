
grade=input("enter grade :")

match grade:

    case "A": print("excellent")
    
    case "B": print("good")
    
    case "C": print("average")

    case _: print("failed")