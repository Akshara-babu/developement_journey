
prev=0

current=1

print(prev,current)

for i in range(1,14): #total 15 numbers print 1,13 and 0,1

    next=prev+current

    print(next)

    prev=current

    current=next




