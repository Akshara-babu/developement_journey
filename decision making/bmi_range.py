
weig_in_kg=int(input("enter weight:"))

he_in_cm=int(input("enter height:"))

height_in_m=he_in_cm/100

bmi= weig_in_kg/(height_in_m)**2

bmi=round(bmi)

print(bmi)

if bmi<20:

    print("undeweight")

elif bmi>=20 and bmi<25:

    print("normal")

elif bmi>=25 and bmi<30:

    print("overweight")

else:

    print("obese")












