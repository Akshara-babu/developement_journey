  #find the sum of digits in cube

number=123

sum=0

while(number!=0):    #1234!=0

    last_digit=number%10  #last digit=1234%10=4

    qb=last_digit**3  #qb=4**3

    sum=sum+qb  

    number=number//10

print(sum)



