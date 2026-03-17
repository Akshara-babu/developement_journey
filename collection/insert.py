
colors=["red","blue","green"]

colors.insert(2,"white")    #2 position that mean red 0,blue 1,,green 2  . 

print(colors)


#-----------------   POP   -------------

colors=["red","blue","green"]

colors.pop(2)                    # pop() remove green 

print(colors)

#-----------------  REMOVE  ---------------------

colors=["red","blue","green"]

colors.remove("red")

print(colors)

#---------------- COUNT  ---------------------

colors=["red","blue","green","green","green"]

print(colors.count("green"))


#---------------   IS  and COPY---------------

aks_fvt_colors=["red","blue","green","green","green"]

sona_fvt_colors=aks_fvt_colors.copy()              

print(aks_fvt_colors is sona_fvt_colors)     # is operator return true or fralse

print(aks_fvt_colors==sona_fvt_colors)       #  == value compare 
