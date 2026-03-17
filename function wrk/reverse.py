
def reverse(word):

    reversed=word[: :-1]

    print(reversed)

reverse("hai")
reverse("excuse me")


#-------------------------------------------------------------------------------------------

def reverse(num):

    while(num!=0):

        last_digit=num%10

        print(last_digit,end="")

        num=num//10

    print()

reverse(122)
reverse(356)

