# chapter 3 strings 
# anything in double quotes is strings 
# now string is a sequence of characters enclosed in double quotes and string is a datatype 
# string sliching means (i mean its obvious dumbass what it will mean) sliching the string to get that part of the string in python and strong is immutable means once string is made u cant change it  

name = "ashmit"

nameshort = name[1:3] # start from index 0 all the way till 3 i.e 3 will not be included 
print(nameshort)
character1 = name[2] # -1 cause its reverse counting and if its the normal way then it will start0 from 0 
print(character1)

#negative sliching 

name = "Ayanika"
print(name[1:3])
print(name[-4:-1]) # convert negative indicies to corresponding positive indicies 
print(name[3:6])
print(name[:]) # if in first place theres no value that means it is zero and if after colon there is no value then it is length or say is same as print(name[0:6])
print(name[0:6]) 

# slicing with skip value 

word = "amazinng"
print(word[1:6:2]) # first resolve [1:6] then skip 2 places to get the values (run the program and u will see it happening and try using the brain as well )

# escape sequence characters  
a = "sup my nigga \n u good ?" # \n helps to create a new line without breaking the string
print(a)

b = "hello everynian ,\n \"wah!\"" # if u want to double quote in of any word use \"_\"  (here _ means a gap not a command like the backlash one) 
print(b)

'''
\n means newline 
\t means tab 
\' means for single quote 
\\ means for backslash
'''


