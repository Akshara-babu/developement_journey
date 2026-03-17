

lst=[10,11,12,13,10,12]

num_count={n:lst.count(n) for n in lst}

print(num_count)

#-----------------------------------------------
#display character count

word="racecar"

char_count={w:word.count(w) for w in word}

print(char_count)

#-----------------------------------------------

text="python programming programming is simple"

words=text.split(" ")#[python:1 ,programming:2]

word_count={w:words.count(w) for w in words}

print(word_count)
#================================================

orders=["tea","coffee","idly","tea","dosa",]

order_count={w:orders.count(w) for w in orders}

print(order_count)