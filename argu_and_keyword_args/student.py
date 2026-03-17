
def student_detail(*args): #args=("vipin",2345,1234,"vipin@gmail.com","cs")

    print(args[0],args[3]) # numbers nthann not idea but kwargs seperate define cheyunnu that means key value pair

student_detail("vipin",2345,1234,"vipin@gmail.com","cs")

#==========

def employee_detail(**kwargs:dict):#{"name":"hari","dept":"hr","salary":23400}

    print(kwargs.get("name"))   #key value ayit access cheyyunnu

employee_detail(name="hari",dept="hr",salary=23400)

