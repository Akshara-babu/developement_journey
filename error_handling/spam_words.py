def spam_words(sentence):

    count=0

    fr=open("error_handling\\spam_words.txt")

    spam_words=[line.rstrip("\n") for line in fr]

    for w in sentence.split(" ") :
    
        if w in spam_words:

            count+=1
    #print=(len(spam_words)/(sentence.split(" "))*100)
    return count

sentence1="you win free cash"

print(spam_words(sentence1))

assert spam_words(sentence1)==2,"test case1 failed"

print("completed")
  
#----------------------

def spam_word(sentence):

    result=0

    fr=open("error_handling\\spam_words.txt")

    word=[line.rstrip("\n") for line in fr ]

    clean_word=[w for w in sentence.split(" ") if w in word]

    result=" ".join(clean_word)

    return result

sentence="you win free cash"

print(spam_word(sentence))