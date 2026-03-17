
#comprehension= easy way to create a sequence from another sequence

#lst= list comprehension

#set=set comprehension

#dictionary=dictionary comprehension

arr=[10,12,13,14,15]

squares=[num**2 for num in arr]
print(squares)

cube=[num**3 for num in arr]
print(cube)

add_num=[num+10 for num in arr]
print(add_num)

neg=[num-2 for num in arr]
print(neg)