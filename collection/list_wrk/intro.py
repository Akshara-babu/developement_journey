
colors=["red","blue","black"]

colors.append("white")

print(colors)

#------------------  SORT   --------------------


numbers=[1,2,34,56,8,9]

numbers.sort(reverse=True)      #     numbers.sort() -> return ascending order

print(numbers)

colors=["red","blue","black"]   #    print alphabetical order

colors.sort()

print(colors)


colors.reverse()

print(colors)

#============================================  EXTEND   ==========================

colors=["red","blue","black"]   

new_colors=["white","purple","brown"]

colors.extend(new_colors)

print(colors)


colors.append(new_colors)     #  joining with list that means [] sme 

print(colors)



