 #conditional expression
#lang = 'java'

'''if lang == 'python':
    print('lang is python')
elif lang == 'java': # before doing this first run if and else then do elif , here elif means that if doesnt get printed then elif willl get printed in short the variable and if statement do not match with eachother then they will check for elif if it gets matched then it will get printed
    print('lang is java') 
else :
    print('no match')'''
# here if lang was python then the statement would be printed as lang is python but since it is java the else statement gets printed instead , now we will look for different variants 
# switchcase statement is not present in python but we can use elif to do the same thing as switch case statement   but elif if else are enough for this

'''user = 'admin'
logged_in = False

if user == 'admin' and logged_in:
    print('admin page')
else:
    print('bad credentials')

user = 'admin'
logged_in = False

if user == 'admin' or logged_in:
    print('admin page')
else:
    print('bad credentials')

user = 'admin'
logged_in = False

if not logged_in:
    print('please log in')
else:
    print('wlcm')'''

condition = 1

if condition:
    print('evaluated is true')
else:
    print('evaluated is false')

#false values: false , none, zero, any emoty sequence like '' , () , [] , {} , any empty mapping or collection like {} , set() etc
    