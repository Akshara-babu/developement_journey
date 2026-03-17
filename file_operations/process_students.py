fr_passed_student=open("file_operations\\passed_students.txt","r")

all_students=open("file_operations\\passed_students.txt","r")

all_students_list=[line.rstrip("\n") for line in all_students]

passed_students_list=[line.rstrip("\n") for line in  fr_passed_student]

print("all",all_students_list)

print("pass",passed_students_list)

failed_students=set(all_students_list).difference(passed_students_list)

print("failed",failed_students)