
lst=[10,20,30,40]

index=int(input("enter index")) 

try:

    print(lst[index])

except Exception as e:

    index=int(input("enter index"))

    print(lst[index])

finally:

    print("file operation")

    print("db...,count")

#---------------------------------------------

age=int(input("enter age"))

if age<18:

    raise Exception("invalid age")

else:

    print("accsess granted")


#------------------------------------------------

password=input("enter password")

if len(password)<6:

    raise Exception ("invalid password")

else:

    print("correct") 
