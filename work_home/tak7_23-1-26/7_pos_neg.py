
#Write a program using match–case to check whether a given number is positive, negative, or zero.
num=int(input("enter a number :"))

match num:

    case 0:print("zero")

    case _ if num<0:print ("-ve")

    case _ if num>0:print("+ve")

    case _:

        print("invalid")

    


