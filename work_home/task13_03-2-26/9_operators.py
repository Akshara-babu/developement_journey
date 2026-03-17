
#Write a program using match–case to perform addition, subtraction, multiplication, or division based on user choice.

num1=int(input("enter num1:"))

num2=int(input("enter num2:"))

operators="+-*/"

operators=input("enter operators :")

match operators:

    case "+":

        print(num1+num2)


    case "-":

        print(num1-num2)

    case "*":

        print(num1*num2)

    case "/":

        print(num1/num2)






