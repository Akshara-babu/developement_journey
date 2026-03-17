
mark1=int(input("enter mark1: "))
mark2=int(input("enter mark2:"))
mark3=int(input("enter mark3:"))

total=mark1+mark2+mark3
grace_mark=(total%100)*2
total2=grace_mark+total

if total2>140:

    print("GRADE A")

elif total2>130 and total2<=140:

    print("GRADE B")

elif total2>120 and total2<=130:

    print("GRADE C")

else:

    print("FAIL")




