a = "harry!!!!!! !!!!!! Haryyy harry"
print(len(a))
print(a.upper()) #strings are immutable 
print(a.lower())
print(a.rstrip("!"))
print(a.replace("harry","zenox")) #it replaced harry to zenox but did not changed the trailing exclamation marks 
print(a.split(" ")) # by split list is created and the string is splitted by space 

blogheading = "introduction to python"

print(blogheading.capitalize())
print(blogheading.upper()) #do not take any arguments in upper and lower string 

str1 = "welcome to the terminal"
print(len(str1))
print(len(str1.center(50))) # it will center the string in a field of width 50 in short it added more 27 spaces so that it comes at the centre of the field of width 50 
print(a.count("harry")) #it will count the number of times harrry is preseny in the string a 

str2 = "welcome to the house" 
print(str2.endswith("!!!")) #it will check whether the string str2 ends with !!! or not if it ends then true or else false ez 
print(str2.endswith("to", 4, 10)) # it will check whether the string str2 ends with house or not if it ends then true or else false ez

str3 = "meet nigga hes an "
print(str3.find("ish")) #find helps to find the index of the first occurrence of the substring "nigga" in the string str3 if i add ish that means it will show minus meaning the word ish aint present in the string 



print(str3.index("nigga")) #index helps to find the index of the first occurrence of the substring "nigga" in the string str3 
print(str3.index("ish")) #index helps to find the index of the first occurrence of the substring "nigga" in the string str3 

