
colors={"red","blue","black","yellow","green","red"}

for ch in colors:

    print(ch)


numbers={10,2,3,4,5,6,6,True,"hai"}

for num in numbers:

    print(num)

#================================  ADD   =============================

fruits={"apple","orange","grape","banana"}

fruits.add("dragon fruit")

print(fruits)

#======================  UNION , INTERSECTION  , DIFFERNCE   =====================

set_a={10,20,30,40,60,70,100}

set_b={30,20,10}

u_set=set_a.union(set_b)

print(u_set)

i_set=set_a.intersection(set_b)

print(i_set)

d_set=set_a.difference(set_b)

print(d_set)





print(set_a.issuperset(set_b))  #true

print(set_b.issubset(set_a))    #true

