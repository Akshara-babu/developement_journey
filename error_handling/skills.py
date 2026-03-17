def skills(line):

    result=" "

    fr=open("error_handling\\skills.txt")

    skills_words=[line.rstrip("\n") for line in fr]

    cleaned_word=[w for w in line.split(" ") if w in skills_words]

    result=" ".join(cleaned_word)

    return result

line1 ="A software developer uses Python , Java , JavaScript , C++ , React , Node.js , SQL , Docker , Kubernetes , Aws , Azure , Git , CI/CD "

print(skills(line1))

# assert skills(line1)=="Python Java JavaScript C++ React Node.js SQL Docker Kubernetes Aws Azure Git CI/CD","test case failed"

# print("completed..............")
     

