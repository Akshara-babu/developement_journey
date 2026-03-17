
daily_calories={

    "sun":2300,
    "mon":3400,
    "tue":4300,
    "wed":5300,
    "thu":6900,
    "fri":9000,
    "sat":6800

}


for key in daily_calories:

    print(key,daily_calories[key])


#total calories

total_calories=0

for key in daily_calories:

    cal=daily_calories[key]

    total_calories+=cal

    print(total_calories)

#average calories

avg_cal=total_calories/len(daily_calories)

print(avg_cal)
