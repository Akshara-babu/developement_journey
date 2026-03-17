#create a new collection that contain recursive numbers

nums=[10,11,10,11,12,13,14,15,16,15]

recursive_num={i for i in nums if nums.count(i)>1 }

print(recursive_num)

#---------------------------------------------

#print non recursive char
#print recursive char whose count>2

word="racecarfast"

recursive_char={w:word.count(w)  for w in word if word.count(w)>2}
print(recursive_char)


non_recrusive=[ w for w in word if word.count(w)==1]
print(non_recrusive)