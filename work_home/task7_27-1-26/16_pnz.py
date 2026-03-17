"""
16. Write a program to determine the type of number based on its value.
* Less than 0 → Negative
* Equal to 0 → Zero
* Greater than 0 → Positive
"""
value=int(input("enter value:"))

if value<0:
    print(value,"is negative")

elif value==0:
    print(value,"is zero")

else:
    print(value,"is positive")

