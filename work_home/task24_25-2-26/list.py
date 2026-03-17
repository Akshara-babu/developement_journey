
products = [
    [1, "iPhone 15", "Apple", "Electronics", 79999, 120],
    [2, "Galaxy S24", "Samsung", "Electronics", 74999, 150],
    [3, "MacBook Air M2", "Apple", "Electronics", 114999, 80],
    [4, "Air Jordan Shoes", "Nike", "Footwear", 12999, 200],
    [5, "Noise Smartwatch", "Noise", "Accessories", 2999, 300],
    [6, "HP Pavilion Laptop", "HP", "Electronics", 65000, 60],
    [7, "Levi's Jeans", "Levi's", "Clothing", 2499, 250],
    [8, "Boat Rockerz 450", "Boat", "Accessories", 1499, 500]]


#1. display all product names

product_name=[lst[1] for lst in products]
print(product_name)

#2. product with the highest price

highest_price=max([lst[4] for lst in products  ])
print(highest_price)
highest_price=[lst[1] for lst in products if lst[4]==highest_price]
print(highest_price)

#3. display electronics products


electronic_product=[lst[1]for lst in products if lst[3]=="Electronics"]
print(electronic_product)


#4. display products where the brand is Apple

apple_product=[lst[1] for lst in products if lst[2]=="Apple"]
print(apple_product)

#5. which category has most products

all_category=[p[3] for p in products]
category_count={c:all_category.count(c) for c in all_category}
category_count_list=[[v,k] for k,v in category_count.items()]
print(sorted(category_count,reverse=True))

#6. product with maximum stock
max_stock=max([lst[5] for lst in products])
print(max_stock)
max_stock=[lst[1] for lst in products if lst[5]==max_stock]
print(max_stock)

#7. list all categories

all_category=[lst[3] for lst in products ]
print(all_category)
