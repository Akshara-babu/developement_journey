"""
ask:
- Ask for monthly income

If income ≥ 25,000:
    - Ask for credit score
    - If credit score ≥ 700:
        "Loan approved"
    - Else:
        "Low credit score"
Else:
    "Income not sufficient"

"""

income=int(input("enter income:"))

if income>=25000:

    score=int(input("enter score:"))

    if score>=700:
        print("loan approved")

    else:print("low credit score")

else:print("income not sufficient")



