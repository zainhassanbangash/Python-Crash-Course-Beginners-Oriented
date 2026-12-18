# python functions
'''

A function is a block of code that is used to perform a specific task.For example:
In real-world example : Game devs can create several functions like: move(),stop()
,fire() etc to write multiple tasks for a character.
This style of programming makes the code reusable,debuggable and improves its modularity

'''
def helloworld(): # this is function definition

    print("Hello world") # this is the body of the function

helloworld() # this is the function call
helloworld()
helloworld()

# we can call hello world as many times as we want

#Types of functions in python
'''
Functions are having generally two types: builtin and userdefined

BUILT-IN FUNCTION:

builtin functions are those that are already present in py std library and can
be used in our own program and doesnot need to be imported.Examples: print(),sum()

USER-DEFINED FUNCTION:

user defined functions are those that are created by users manually and then called 
for own purpose.

'''

# Function Parameters and Arguments
'''
Function Parameters are the variables that are placed within the definition of a function
which gets the actual values called arguments.

Function Arguments are the actual values that are passed to the function parameters(var)during 
function call.

'''
def greet(user_name): # this is a parameter

    print(f'HI good morning{user_name}')

greet('Zain')
greet('Aoun')   # these strings passed are actual arguments
greet('Ali')

# Function return values

'''
Sometimes we want that a function should return a value then we use return keyword
the value after return is passed to where the function is called.
'''
def _greet_(name):

    gr='hello '+name
    return gr

result=_greet_('Zain')
print(result)

# Function with default parameter values or Default Arguments
'''
Sometimes we assign the value as an argument to the parameter whiehout passing the argument
manually it is called default parameter value or default arguments

'''
def sum_num(a,b=1): # here the value of b is default as 1

    return a+b

display=sum_num(1)
print(display)

# Recursion
'''
Recursion or recursive function is an important concept in programming and also in DSA
recursion is when a particular function keep calling itself until a specific base condition
is met.This concept is similar to the iteration one but it contains several statements but this
only contains a specific concised lines.

'''
# factorial example:
'''    5!=5x4x3x2x1--->n(n-1)!-->5.4!
       4!=4x3x2x1
       3!=3x2x1
       2!=2x1
       1!=1
       0!=1'''
def factorial(num):
    if num==0 or num==1:
        return 1
    return num*factorial(num-1)

result_display=factorial(5)
print("The factorial of number is:", result_display)