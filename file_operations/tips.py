
from csv import DictReader

fr=open("file_operations\\tips.csv")

#csv=> list_of_dictionary [csv.py > DictReader]

data=list(DictReader(fr))

print(data)

day_wise_summary={}

for d in data:

    day=d.get("day")

    tip=float(d.get("tip"))

    if day in day_wise_summary:

        day_wise_summary[day]+=tip

    else:
        day_wise_summary[day]=tip

print(day_wise_summary)

#day with highest revenue

highest_revenue={}

for d in data:

    day=d.get("day")

    total_bill=float(d.get("total_bill"))

    if day in highest_revenue:

        highest_revenue[day]+=total_bill

    else:
        highest_revenue[day]=total_bill

print(highest_revenue)

print(max(highest_revenue,key=highest_revenue.get))

#male or female coustomer paying highest tip



high_tip={}          

for d in data:

    sex=d.get("sex")

    tip=float(d.get("tip"))

    if sex in  high_tip:

        high_tip[sex]+=tip

    else:
        high_tip[sex]=tip

print(max(high_tip,key=high_tip.get))



