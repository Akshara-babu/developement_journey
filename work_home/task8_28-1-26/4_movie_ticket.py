

cus_age=18

seats_avail=5

age=int(input("enter age:"))

if age >= cus_age:

    seat=int(input("enter available seat num:"))

    if seat<=seats_avail:

        print("ticket booked")

    else:print("house full")

else:print("not eligible to watch the movie")




