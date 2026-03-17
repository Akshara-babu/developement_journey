
# Write a program to check whether a given character is uppercase or lowercase.

char=input("enter a character:")

asci_value=ord(char)

if asci_value in range(97,123) or asci_value in range(65,91):

    print("alphabet")

else:
    print("not alphabet")
          
