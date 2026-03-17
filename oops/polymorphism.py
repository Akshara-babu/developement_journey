"""
definition : many forms
"""

#1) method overloading  within same class same method name  different number of parameter

class Calculator:

    def add(self,n1,n2):

        return n1+n2
    
    def add (self,n1,n2,n3):

        return n1+n2+n3
    
    def add (self,n1,n2,n3,n4):

        return n1+n2+n3+n4
    
Calculator_instance=Calculator()

# print(Calculator_instance.add(10,20))   #  last step only wrking   
#print(Calculator_instance.add(10,20,30))
print(Calculator_instance.add(10,20,30,40))


    
