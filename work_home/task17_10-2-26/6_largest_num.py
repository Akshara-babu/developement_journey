
#Write a function that takes three numbers as parameters and returns the largest number.

def number(n1,n2,n3):

    if n1>n2:

        return n1 
    
    elif n2>n3:

        return n2
    
    elif n3>n2:

        return n3
    
print(number(1,2,3))

print(number(20,40,100))


