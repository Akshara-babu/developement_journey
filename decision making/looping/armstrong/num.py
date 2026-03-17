
number=int(input("enter a number:")) #153

result=0

number_copy=number    #number copy=153

number_length=len(str(number))  #len=3

while(number!=0):

    last_digit=number%10  

    expo=last_digit**number_length

    result=result+expo

    number=number//10

if (number_copy==result):

    print("armstrong")

else:

    print("not armstrong")

