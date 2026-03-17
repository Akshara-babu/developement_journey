
cus_coupon_code="@123"
amount=5000

coupon_code=input("enter coupon code:")

if cus_coupon_code==coupon_code:

    amt=int(input("enter amt:"))

    if amt>=1000:
        print("coupon applied")

    else:print("minimum purchase not met")

else:print("invalid coupon")


