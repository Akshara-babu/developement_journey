
#Write a program using match–case to print the number of days in a month based on the month name

num_days=input("enter no of days:")

match num_days:


    case "31":

        print ("jan","mar","may","jul","aug","oct","dec")

    case "30": 

        print("apr","jun","sep","nov")
    
    case "28":

        print(("feb"))