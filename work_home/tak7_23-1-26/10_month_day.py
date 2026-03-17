#Write a program using match–case to print the number of days in a month based on the month name.

num_days=int(input("enter num of days:"))

match num_days:

    case "jan"|"march"|"may"|"jul"|"aug"|"oct"|"dec":
    
        print("31")
    case "apr"|"jun"|"sep"|"nov":
        print("30")

    case "feb":
        print("28")

    case _:
        print("error....")


