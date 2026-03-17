"""
lambda_function

definition : anonymous function with single parameter

syntax:  var_name=lambda p1,p2:expression
"""

add_number= lambda n1,n2: n1+n2

print(add_number(200,300))

sub_number=lambda n1,n2:n1-n2

print(sub_number(200,2))

cube=lambda n: n**3

print(cube(2))


odd_even=lambda num:"even" if num%2==0 else "odd"

print(odd_even(3)) 





#create a lambda function is_positive return true if number is positive else return false

positive_negative=lambda num:"true" if num>=0 else "false"

print(positive_negative(-2))

