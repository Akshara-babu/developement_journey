
numbers_list=[ i for i in range(1,11)]
print(numbers_list)

#===================================================

#num=[2,4,6,8,10]
#create a new list that contains double of each number

num=[2,4,6,8,10]
list=[i*2 for i in num]
print(list)

#===================================================

#create a list of even numbers from range of 20 to 50

#step1
even=[i for i in range(20,51,2)]
print(even)

#step2
even=[i for i in range(20,51) if i%2==0]
print(even)


#==================================================
#create a new list that contain words length >3

words=["apple","bat","carrot","elephant","ball","red"]

word_length=[w for w in words if len(w)>3]

print(word_length)

#===================================================


