"""
20. Write a program to determine exam result category.
* Marks ≥ 90 → Distinction
* Marks ≥ 60 → First class
* Marks ≥ 40 → Pass
* Below 40 → Fail
"""
result=int(input("enter mark:"))

if result>=90:
    print("distinction")

elif result>=60:
    print("first class")

elif result>=40:
    print("pass")

else:
    print("fail")





