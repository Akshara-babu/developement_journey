
signal=input("enter a colour:")

match signal:
    
    case "red": print("STOP")

    case "yellow": print("WAIT")

    case "green": print("GO")

    case _: print("errorr.....")


