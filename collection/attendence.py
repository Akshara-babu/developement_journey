
attendence=["H","P","O","P","H","P","P","H","P"]

print(attendence)


#next method----------------------------

for  at in attendence:

    print(at)

#--------------------------------

holiday_count=0

present_count=0

for att in attendence:

    if att=="H":

        holiday_count+=1

    elif att=="P":

        present_count+=1


print("holiday count",holiday_count)

print("present count",present_count)



  
