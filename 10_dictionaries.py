# dictionary is a collection of key value pairs and it is also mutable 
d ={} # empty dictionary 

marks = {
    "ashmit":100,
    "zen": 78,
    "nigga": 99
}

# marks = [[" harry", 100]] list of list can be applied 

# print(marks, type(marks))
print(marks["ashmit"]) # this will show the corresponding marks of ashmit 

# dictionary methods 

marks = {
    "ashmit":100,
    "zen": 78,
    "nigga": 99
}

print(marks.items()) #  gives a list of key value pairs in the form of tuples 
print(marks.values()) # give the values of the corresponding keys 
print(marks.keys()) # prints the keys 

marks.update({"ashmit":99, "harry": 100}) # can be updated and another name can also be added without doing it manually in the dictionary 
print(marks)

print(marks.get("ashmit2")) # prints none 

# print(marks["ashmit2"]) # print error or returns an error 

# more type methods in notebook 

print(len(marks))
