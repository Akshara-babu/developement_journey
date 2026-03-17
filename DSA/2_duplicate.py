
lst=[10,11,12,11,13,15,14,13]

lst.sort()

for prev in range(0,len(lst)-1):

    next=prev+1

    difference=lst[next]-lst[prev]

    if difference==0:

        print(lst[prev])

        
#=====================================



def find_duplicates(arr):

    arr.sort()

    for prev in range(0,len(arr)-1):
    
        next=prev+1

    difference=lst[next]-lst[prev]

    if difference==0:

        print(arr[prev])

find_duplicates([11,12,11,13,14,13])






