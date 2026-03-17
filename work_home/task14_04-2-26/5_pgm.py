"""
.Write a program using nested loops to print the following:

1
1
1
"""

for r in range(1,4):

    for c in range(1,4):

        if r==c:

            print("1",end="\t")

    print()


