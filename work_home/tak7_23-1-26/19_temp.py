
#19. Write a program to check temperature status.
#* Below 20 → Cold
#* 20–30 → Normal
#* Above 30 → Hot

cel=int(input("enter cel:"))

if cel<20:
    print("cold")

elif cel<=30:
    print("normal")

else:
    print("hot")

