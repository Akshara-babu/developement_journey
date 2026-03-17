
  #def keys(self)
  #def values(self)
  #def items(self)
  #def get(self,key)
  #def pop(self,key)
#-----------------#

employee={"name":"akshara","id":101,"salary":2000,"dept":"hr"}

#==============  KEY  ==============

for k in employee.keys():

    print(k)

#============= VALUES ==============

for val in employee.values():

    print(val)


#===========  ITEMS ===========

for k,v in employee.items():

    print(k,v)

#=========   GET =============

print(employee.get("name"))    #print name

print(employee.get("mail","emptymail"))   # mail not existed print emptymail , we are not  print (emptymail) show none message

#=========== POP ===========

employee.pop("name")  #remove name

print(employee)

#======================================

employee["bonus"]=4000     #add new key bonus=4000 for that list

print(employee)

employee["salary"]+=200   # update  salary+200=2200

print(employee)

















