numbers = [1,2,3,4,5]
# for loops
'''for number in numbers:
    if number == 3:
        print("found")
       # break #breaks out of the loop and the next nums dont get printed
        continue # doesnt break out of the loop but skips the current iteration and goes to the next iteration of the loop
    print(number)'''


'''for number in numbers:
    for letter in 'abc':
        print(number, letter)'''

'''for i in range(1, 11):
    print(i)'''

#while loops 

x = 0 

while True:
    if x==5:
        break
    print(x)
    x+=1 # this is same as x = x+1



while True:
    user = input("Enter quit to stop: ")

    if user == "quit":
        break
   
''' actually for loops prints repeatedly without writing single print code 
again and again .
for example u have 5 fruits a,b,c,d,e 
without for loop u need to write print(a), print(b), print(c) 
and so on but with for loop u can just write for fruit in fruits: print(fruit)
 and it will print all the fruits one by one without writing multiple print statements  



where as while loop works on condition 
suppose u wanna make python asking you password 
so until and unless u give the password it will keep you asking
again and again until u give the correct password




'''
