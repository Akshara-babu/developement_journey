



def add(*args):

    #args=>will be of type tuple

    return sum(args)

print(add(10,20))
print(add(10,20,30))
print(add(10,20,30,40))

#_________________________________________________________

def largest_number(*args):

    return max(args)

print(largest_number(10,90,80))
print(largest_number(40,60,70))

#_____________________________________________________________

def count_of_events(*args):

    evens=[num for num in args if num%2==0]

    return len(evens)

print(count_of_events(10,11,12))
print(count_of_events(10,11,12,13,14,15,16))


#_______________________________________-



def count_of_odd(*args:tuple):

    odd=[num for num in args if num%2!=0]

    return len(odd)


print(count_of_odd(10,11,12,13))
print(count_of_odd(10,11,12,13,14,15,16))

#_______________________________________

def product_of_num(*args):

    p=1

    for num in args:

        p=p*num

    return p

print(product_of_num(1,2,3,))
print(product_of_num(1,2,3,4))
print(product_of_num(1,2,3,4,5))