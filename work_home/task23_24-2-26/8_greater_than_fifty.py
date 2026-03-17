
# From a given list of numbers, create a new list containing only numbers greater than 50 using list comprehension.

list1=[30,78,21,89,51,43,79]

new_list=[ n for n in list1 if n>50]

print(new_list)