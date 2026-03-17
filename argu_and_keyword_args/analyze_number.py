
def analyze_number(*args,**kwargs):
    actions = kwargs.get("action")

    if actions=="max":
        return max(args)
    if actions=="min":
        return min(args)
    if actions=="count":
        return len(args)
    
print(analyze_number(10,11,12,13,14,15,action="max"))
print(analyze_number(10,11,12,13,14,15,action="min"))
print(analyze_number(10,11,12,13,14,15,action="count"))