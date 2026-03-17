
word="aman##aplan**panamawith2car1bike"

#display  alphabet_count, digit count ,special character count

alpha_count=0

digit_count=0

specialchar_count=0

for ch in word:

    if ch.isalpha():

        alpha_count+=1

    elif ch.isdigit():

        digit_count+=1

    elif not ch.isalnum():

        specialchar_count+=1

print(f"alpha count{alpha_count}")

print(f"digit count {digit_count}")

print(f"special char {specialchar_count}")


 
    

 




