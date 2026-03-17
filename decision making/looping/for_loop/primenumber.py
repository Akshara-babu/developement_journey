
number=int(input("enter number:"))  #6

is_prime=True

for i in range(2,number): #2, 3 ,4 , 5, 6

    if number%i==0: 

        is_prime=False #false

        break

print(is_prime)


