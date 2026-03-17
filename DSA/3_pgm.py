
lst1=[10,11,12,13,14]

lst2=[8,11,14,15,16]

for n in lst1:

    if n in lst2:

        print(n)


#============================

lst1_set=set(lst1)

lst2_set=set(lst2)

print(lst1_set.intersection(lst2_set))


#=============================
#method3
#extend method

#=============================

#method4


lst = [10,11,12,13,14]

lst2 = [8,11,14,15,16]

lst.sort()

lst2.sort()

p1=0

p2=0

while(p1<len(lst) and p2<len(lst2)):
    
    if lst[p1]==lst[p2]:
        
        print(lst[p1])
        
        p1+=1
        
        p2+=1
        
    elif lst[p1]<lst2[p2]:
        
        p1+=1
        
    else:p2+=1