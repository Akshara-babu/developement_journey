
num1=int(input("enter number1:"))

num2=int(input("enter number2:"))

num3=int(input("enter number3:"))

if num1<num2 and num3<num1:

    smallest=num1

elif num2> num1 and num2<num3:

    smallest=num2

else:

    smallest=num3

gcd=1

for i in range(1,smallest+1):

    if num1%i==0 and num2%i==0 and num3%i==0:

        gcd=i

print(gcd)



