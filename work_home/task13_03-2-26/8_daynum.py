
# Write a program using match–case to display the day name when the user enters a number (1–7).

day=int(input("enter day:"))

match day:

    case 1:

        print("sunday")

    case 2:

        print("monday")

    case 3:

        print("tuesday")

    case 4:

        print("wednesday")

    case 5:

        print("thursday")

    case 6:

        print("friday")

    case 7:

        print("saturday")

    case _:

        print("invalid......")





