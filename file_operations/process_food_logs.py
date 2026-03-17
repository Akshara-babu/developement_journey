
fr=open("file_operations\\food_logs.txt","r")

food_logs=[]

for line in fr:

    data=line.rstrip("\n").split(",")#"1",break_fast","idly","175","11-1-2025","hari"

    log={"id":data[0],"meal_type":data[1],"name":data[2],"calories":data[3],"date":data[4],"owner":data[5]}

    food_logs.append(log)

print(food_logs)

all_meal_type={di.get("meal_type") for di in food_logs}
print(all_meal_type)

