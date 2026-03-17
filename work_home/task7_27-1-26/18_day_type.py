""""
18. Write a program to display day type based on day number.
* 1–5 → Working day
* 6–7 → Weekend

"""
number=int(input("enter number:"))

if number<=5:
    print("working day")

elif number<=7:
    print("weekend")

else:
    print("invalid")