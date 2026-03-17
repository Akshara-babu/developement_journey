fr=open("file_operations\\flight.txt")

flight_log=[]

for line in fr:

    data=line.rstrip("\n").split(",")#["1949","January","112"]


    log={"year":data[0],"month":data[1],"passengers":int(data[2])}

    flight_log.append(log)

    print(flight_log)

year_wise_count={}

for p in flight_log:

    year=p.get("year")#1949 :112+100

    p_count=p.get("passengers")#112

    if year in year_wise_count:

        year_wise_count[year]+=p_count

    else:

        year_wise_count[year]=p_count 

print(year_wise_count)

year_wise_count_sorted=sorted(year_wise_count,key=year_wise_count.get)

print(year_wise_count_sorted)
    