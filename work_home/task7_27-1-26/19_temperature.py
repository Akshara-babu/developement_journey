"""
19. Write a program to check temperature status.
* Below 20 → Cold
* 20–30 → Normal
* Above 30 → Hot 
"""

temperature=int(input("enter temp:"))

if temperature<20:
    print("cold")

elif temperature>30:
    print("hot")

elif temperature<=30:
    print("normal")

else:
    print("invalid")