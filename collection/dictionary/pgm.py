
pen={"id":6,"title":"inkpen","price":10,"quantity":8}

print(pen)

print(pen["price"])

#add

pen["quantity"]+=10     #add 10 to existing quantity that means 8+10

print(pen)

#code=sku12

pen["case"]="sku12"

print(pen)           #add case=sku12 in the existing list



#chk key exist or not

if "offer" in pen:

    print("yes")

else:

    print("no")



