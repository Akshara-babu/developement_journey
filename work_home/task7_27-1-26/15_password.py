
#Write a program to check whether a given password is valid or invalid(Minimum length: 8 characters)

password=(input("enter password:"))


if len(password)<8:

    print("password invalid")

else:
    print("valid")
