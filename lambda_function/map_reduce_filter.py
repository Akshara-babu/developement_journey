
                    # MAP 

lst=[10,12,13,16,17]

map_squares=list(map(lambda n:n**2,lst))

print(map_squares)



com_squares=[num**2 for num in lst]

print(com_squares)

#____________________________________________________________________________________

                     #FILTER
lst=[10,12,13,16,17]


even=list(filter(lambda n:n%2==0,lst))

print(even)


com_even=[num for num in lst if num%2==0]

print(com_even)

#______________________________________________________________________________________


                       #REDUCE

                       #