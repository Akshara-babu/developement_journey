"""
3. Write a program to print the grade based on marks:
* 90 and above → A
* 75–89 → B
* 50–74 → C
* Below 50 → Fail

"""
mark=int(input("enter mark:"))

if mark<50:

    print("fail")

elif mark<=74:

    print("C")

elif mark<=89:

    print("B")

else:

    print("A")






