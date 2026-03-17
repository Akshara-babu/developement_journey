
employees=["hari","sruthi","priya","rahul"]

fw=open("file_operations\\employees.txt","w")

for e in employees:

    fw.write(e+"\n")

print("completed...............")