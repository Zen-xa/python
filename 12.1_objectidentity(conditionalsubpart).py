a = [1,2,3]
b = [1,2,3]
c =a
print(c==a)
print(id(a))
print(id(b))
print(id(c))
print(a is b) # gives false because both have different ids 
print(a is c) # gives true because both have the same ids
