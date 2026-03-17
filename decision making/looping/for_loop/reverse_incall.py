
word=input("enter word:")   #java
                            #0123

word_length=len(word)-1     #4-1=3   length counting starts 1,2..... 

result=""

for i in range(word_length,-1,-1):

    result=result+word[i]

print(result)



