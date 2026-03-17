#create a new list that contain palindrome words

word=["mad","test","tan","dad","stats","racecar"]

palindrome=[w for w in word if w[::-1]==w]

print(palindrome)

