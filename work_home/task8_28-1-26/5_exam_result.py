"""
Task:
- Ask for roll number

If roll number exists:
    - Ask for marks
    - If marks ≥ 40:
        "Pass"
    - Else:
        "Fail"
Else:
    "Invalid roll number"
"""
roll_no=15
mark=50

roll_num=int(input("enter roll number:"))

if roll_num==roll_no:

    mark=int(input("enter mark:"))

    if mark>=40:

        print("pass")
        
    else:print("fail")

else:print("invalid roll number")






