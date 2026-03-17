
user_pin=345

balance=2000

pin=int(input("enter pin:"))

if pin==user_pin:

    withdraw_amt=int(input("enter amount:"))

    if withdraw_amt<=balance:

        print("withdrawal successful")

    else:
        print("insufficient balance")

else:
    print("incorrect pin")


