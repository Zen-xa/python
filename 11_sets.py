# e = set() # dont use s = {} as it will create an empty dictionary 
# s = {1 , 4 ,6, 8 , 6 , 9 , 1  }

# print(s)

# # sets methods 
# s = {1 , 4 ,6, 8 , 6 , 9 , 1  }
# print(s, type(s))
# s.add(577) # adds a element in the set 
# print(s)

# s.clear()
# print(s)

# # there is no way to change items in sets and cant contain duplicate values

# # sets operations
# print(len(s))
# print(s, type(s))

p = {1, 2, 3, 4, 5}

print(p)
print(len(p))
p.add(6)
print(p)
p.remove(1)
print(p)
p.clear()
print(p)

print(p.union({8, 9 , 10}))
print(p.intersection({8, 9 , 10}))
s = {8, 7, 12, "Harry", (1,2)} # if the 1 and 2 were in a list it would cause an error since  a set cannot have a list in it and sets cant be indexed
print(s)