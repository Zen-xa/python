# python lists are containers to store a set of values of any data type 

friends = ["apple", "nigga", 5 ,678.09, "niggamon", "niggesh"]

print(friends[0])
friends[0]= "grapes"
print(friends[0]) # here it changed cause lists are mutable unlike strings 
# a list can be indexed just like a string 

print(friends[1:4]) 


# list methods 
#unlike string in list method the original list can be changed as well but the string cant be changed at all 
friends.append("harry") # append method means inserting a value or name or anything at the end of the list
print(friends)

l1 = [3, 4 , 459 , 8, 98, 70]
# l1.sort()
# print(l1) # sort method helps to arrange it 

# l1.reverse()
# print(l1) # reverse method reverse the list (i mean obvious dumbass)

# l1.insert(3, 3333) # insert method here insert 3333 such that its index is in the list is 3 
# print(l1)

# l1.pop(3)
# print(l1.pop(3))
# print(l1)

# value = l1.pop(3)
# print(value)

marks = []

f1 = int(input("enter marks : "))
marks.append(f1)
f2 = int(input("enter marks : "))
marks.append(f2)
f3 = int(input("enter marks : "))
marks.append(f3)
f4 = int(input("enter marks : "))
marks.append(f4)

marks.sort()
print(marks)


# if we dont use int(input()) then it wont be sorted it will make a list but it wont be sorted or arranged from small to big 



numbers = []

f1 = int(input("enter number : "))
numbers.append(f1)
f2 = int(input("enter number : "))
numbers.append(f2)
f3 = int(input("enter number : "))
numbers.append(f3)
f4 = int(input("enter number : "))
numbers.append(f4)

numbers.sort()
print(numbers)
print("sum", f1+f2+f3+f4)

# or u can write like this as well in an efficient way 
numbers = [6, 89, 8, 5]
print(sum(numbers))
