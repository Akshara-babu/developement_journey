
# Create a list of numbers from 1 to 30 and use list comprehension to create a new list containing numbers divisible by 3 and 5.

num_list=list(range(1,31))

divisible=[n for n in num_list  if  n%3==0 and n%5==0] 

print(divisible)