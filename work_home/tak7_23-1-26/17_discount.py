
#17. Write a program to calculate discount eligibility based on purchase amount.
#* Above 5000 → 20% discount
#* 2000–5000 → 10% discount
#* Below 2000 → No discount

amt=int(input("enter amt:"))

if amt>5000:
    print("20% discount")

elif amt>=2000 and amt<=5000:
    print("10% discount")

elif amt<2000:
    print("no discount")





