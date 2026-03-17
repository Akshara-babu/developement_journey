
#Stress Level Indicator
#   Input: stress_score (1 to 10)
#  Conditions:
# If score between 1 and 3 → Low Stress
#If score between 4 and 6 → Moderate Stress
#f score between 7 and 10 → High Stress


stress_score=int(input("score :"))

if stress_score>=1 and stress_score<=3:

    print("low stress")

elif stress_score>=4 and stress_score<=6:

    print("moderate stress")

elif stress_score>=7 and stress_score<=10:

    print("high stress") 

 


