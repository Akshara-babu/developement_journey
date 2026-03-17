
numbers=[-1,-1,10,11,12,13,-13,-15,4,5,0]

posi_list=[]

neg_list=[]

for num in numbers:

    if num<0:

        neg_list.append(num)

    elif num>0:

        posi_list.append(num)


print("positive",posi_list)

print("negative",neg_list)



