
name="luminar technolab"

print(name.casefold())    #all lowercase

print(name.capitalize())   #first letter capital

#------------------------------------------------------------------
word="hello"

print(word.isalpha())  #only alphabets

print(word.isdigit())  #only numbers

#-------------------------------------------------------------------

word="welcome12"

print(word.isalnum())   #alphabet and numbers

#-------------------------------------------------------------------

word="luminar technohub"

print(word.startswith("lu"))  #lu is the prefix -starting letter or letters

print(word.endswith("hub"))    #hub is the suffix -ending letter or letters

#--------------------------------------------------------------------------

word="   welcome home   "

print(word.strip())

#------------------------------------------------------------------------

word="/nluminar/m"

new_word=word.strip("/n")        #remove /n  and create new word

new_word=new_word.strip("/m")    #remove /m and create new word

print(new_word)                  #print  new word-- luminar







