
orders={"tea":15,"coffee":21,"dosa":34,"rice":67}

orders_list=[[v,k]for k,v in orders.items()]

print(sorted(orders_list,reverse=True))

#=================================================

languages=["thamil","malayalam","kannada","telungu","kannada","telungu","thamil","malayalam","thamil","malayalam"]

language_count={ch:languages.count(ch) for ch in languages}

language_count=[[v,k] for k,v in language_count.items()]

print(sorted(language_count,reverse=True))