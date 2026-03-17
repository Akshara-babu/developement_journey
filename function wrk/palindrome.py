
def palindrome(num):

    num_copy=num

    result=0

    while(num!=0):

        digit=num%10

        result=result*10+digit

        num=num//10

    print("palindrome"if num_copy==result else "not palindrome")

palindrome(123)
palindrome(34567)


