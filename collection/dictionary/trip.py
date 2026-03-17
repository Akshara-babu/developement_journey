
kashmir={

    "akshara":0,
     "sona":3000,
    "sreya":5000,
    "reshma":10000,
    "stephy":300,
    "adithya":400

    
}

total_expense=0

for v in kashmir.values():

    total_expense+=v

print(total_expense)



individual_split=round(total_expense/len(kashmir))

print(individual_split)


spend_wise={}

for k,v in kashmir.items():

    payment=individual_split-v

    spend_wise[k]=payment

print(spend_wise)






