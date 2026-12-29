# arithmetic operators 
a = 10
b = 5
print(a + b)  # addition
print(a - b)  # subtraction
print(a * b)  # multiplication
print(a / b)  # division
print(a % b)  # modulus
print(a ** b) # exponentiation

# assignment operators 
a = 4-2 # assign 4-2 in a 
print(a)
b = 6
b += 3 # Increment the value of b by 3 and then assign it to b 
b -= 3 # decrement the value of b by 3 and then assign it to b 
print(b)

# comparison operators (written value is always boolean)

d = 5<4 
print(d)
e = 5>=5
print(e)
f = 5==5 # always can be used where 2 values are equal or not 
print(f)
g = 5!=4
print(g)

# logical operators 

h = True or False 
# truth table of 'or'
print("True or False is ", True or False)
print("True or True is ", True or True)
print("False or True is ", False or True)
print("False or False is ", False or False)



# truth table of 'and' 
i = True and False 
print("True and False is ", True and False)
print("True and True is ", True and True)
print("False and True is ", False and True)
print("False and False is ", False and False)



# use alt then click to select where ever u want changes this is multi cursor functionality 

print(not(False)) #not operator is used to reverse the boolean value of the given statement 
print(not(True))  



print(" the average of the 2 number is:", (a+b)/2) # make sure to put bracket to maintain accuracy 
print(" the square of the number is:", a**2) # this will give the square of the 2 numbers
# print(" the square of the number is:", a^2) this is the incorrect way to find the square of a number 
