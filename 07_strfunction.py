name = "ashmit"

print(len(name)) # len gives u the length of the string (i mean its obvious )
print(name.endswith("it")) # ends with checks whether the ending letters in the function or say in the () is true or false thats it 
print(name.startswith("aS")) # same as ends with but here it will start from the beginning 
print(name.startswith("as"))

print(name.capitalize()) # capitalizes only the starting letter or the first letter , it do not capitalize the whole thing 
print(name.lower()) # all letters in lower case 
print(name.upper()) # all letter in uppercase 
print(name.title()) # kind of same as capitalize now if u want to put some value then it will be like this
print(name.title()) # kind of same as capitalize now if u want to put some value then it will be like this

name2 = "kylian dictator"
print(name2.title()) # kind of same as capitalize in short it capitalizes the first letter of each word 
print(name2.replace("dictator", "mbappe").replace("kylian", "number 9")) # this is called chaining of the replacing strings 


name = " sup   my nigga"
print(name.find("   "))

name = " sup  my nigga"
print(name.find("  "))

name = " sup my nigga"
print(name.find("  "))

# it gives the index where what u want to find if theres nothing to find or say it already exist then it will give -1 as output in other words FIND helps to find the sub string from the parental string 

name = " sup  my nigga"
print(name.find("  "))
print(name.replace("  ", " "))

print(name)
#strings are immutabel which means that u cannot change them by running functions on them 
