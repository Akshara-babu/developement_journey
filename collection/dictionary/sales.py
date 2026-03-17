
sales_report={

    "sun":50000,
    "mon":60000,
    "tue":56000,
    "wed":35000,
    "thu":46000,
    "fri":89000,
    "sat":22000,
    
}

for sale in sales_report:

    print(sales_report[sale])


#total sale

total_sales=0

for sale in sales_report:

    total=sales_report[sale]

    total_sales+=total

    print(total_sales)


#avg sales

avg_sales=total_sales/len(sales_report)

print(avg_sales)


#display where sales< avg sales

for sale in sales_report:

    total=sales_report[sale]

    if total< avg_sales:

        print("day wiith low sales",sale,total)









