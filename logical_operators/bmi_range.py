#bmi in range of 19 to 25

weight_in_kg=44

height_in_cm=160

height_in_m=height_in_cm/100

bmi_range=weight_in_kg/height_in_m**2

is_in_range=bmi_range>=19 and bmi_range<=25

print(is_in_range)

