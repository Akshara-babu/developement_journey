
num=1234

count=0

while(num!=0):

    last_digit=num%10

    count=last_digit+count

    num=num//10

print(count)



