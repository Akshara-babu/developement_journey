"""
Create a program that:
Takes student name
Takes course fee
Takes amount paid
Raise error if:
Fee is negative
Paid amount is negative
Paid amount is greater than fee
Handle invalid input
Always print "Registration Process Finished" using finally
"""
try:

    student_name=input("enter name:")

    course_fee=int(input("enter course fee:"))

    amt_paid=int(input("enter amt:"))

    if course_fee<0:

        raise Exception ("error")

    if amt_paid<0 :

        raise  Exception("paid amt is negative")

    if amt_paid>course_fee:

        raise Exception("paid amt greater than fee")

except Exception as e:

    print(e)

finally:

    print("registration process finished")


    
