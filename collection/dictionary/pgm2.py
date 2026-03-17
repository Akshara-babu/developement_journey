"""
Create a dictionary:
account_number
holder_name
balance
Tasks:
Deposit 5000
Withdraw 2000
Check if balance is less than 1000 → print "Low Balance"
"""

customer={"account_number":"123@kjh","holder_name":"sujith","balance":30000}

customer["balance"]+=5000

print(customer)



if customer["balance"]>2000:

    customer["balance"]-=2000

else:

    print("insufficent balance")





if customer ["balance"]<1000:

        print("low balance")

else:

        print("not less than 1000")


    


