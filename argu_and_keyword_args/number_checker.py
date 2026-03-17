
def number_checker(*args,**kwargs):

    type=kwargs.get("type")

    if type=="even":

        even=[num for num in args if num%2==0]

        return (len(even))
    
    elif type=="odd":

        odd=[num for num in args if num%2!=0]

        return (len(odd))
    
    elif type=="positive":

        positive=[num for num in args if num>0]

        return (len(positive))
    
    elif type=="negative":

        negative=[num for num in args if num<0]

        return len(negative)
    
print(number_checker(10,11,12,13,14,15,type="even"))
print(number_checker(10,11,12,13,14,15,type="odd"))
print(number_checker(10,11,12,13,14,15,type="positive"))
print(number_checker(10,11,12,13,14,15,type="negative"))
    