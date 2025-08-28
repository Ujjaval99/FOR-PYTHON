class employe:
    salary = 120000 # this is a class attribute
    language = "Python"

a = employe()
a.language = "java"    # this is an object attribute
print(a.salary,a.language) 

#when we use object attribute it come over on class attribute

