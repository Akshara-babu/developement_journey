
number=int(input("enter a number:"))

number_copy=number

result=0

while (number!=0): #121  12    1

    digit=number%10 #121%10 =1   12%10=2    1%10=1

    result=result*10+digit  #0*10+1=1  1*10+2=12  12*10+1=121

    number=number//10  #121//10=12   12//10=1   121//10=1

if result==number_copy :

    print("palindrome")

else:

    print("not palindrome")





