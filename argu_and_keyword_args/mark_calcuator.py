
def mark_calculator(*args,**kwargs):

    type=kwargs.get(type)
    
    options = kwargs.get("option")
    
    if options=="average":

        avg = sum(args)/len(args)

        return avg
    
    elif options =="total":

        return sum(args)
    
    elif options=="highest":

        return max(args)
    

print(mark_calculator(23,45,43,56,56,56,option="average"))
print(mark_calculator(23,45,43,56,56,56,option="total"))
print(mark_calculator(23,45,43,56,56,56,option="highest"))