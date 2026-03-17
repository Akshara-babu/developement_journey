
expenses=[1000,30000,1600,20000,40000,30000,80000,40000,50000,40000,60000,40000]

print(expenses)

for ex in expenses:


    print(ex)

    
#total and avg-----------------------



total=0

for ex in expenses:

    total+=ex

print(total)

print("avg expenses",total  /len(expenses))




