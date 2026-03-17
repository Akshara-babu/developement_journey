db_password="password@123"

db_otp="4343"

password=input("enter password")

if password==db_password:

    user_otp=input("enter otp")

    if user_otp==db_otp:
        
        print("login successful")

    else:

        print("incorrect otp")

else :

    print("incorrect password")