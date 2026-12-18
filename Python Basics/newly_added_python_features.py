# Advanced Python 

# Walrus Operator(:=)

'''

From onward python version 3.8, walrus operator which is := used when we have to assign
and evaluate the value inside an expression at once this method is convinent and most of the
developers uses it to write efficient code in few lines.

'''
# example_1:

# we have to check whether the length of a list is less than equal to 3 in ordinary method

list_=[1,2,3,4,5,6]
length=len(list_)

if (length<=3):
    print(f'The length of the elements of a list is: {length} and smaller as required!')
else:
    print('The legth of elments exceeded as required')

# example_1 modified:

print('Another modified way to write it as:')
if (length:=len([1,2,3,4,5])<=3):
    print(f'The length of the elements of a list is: {length} and smaller as required!')
else:
    print('The legth of elments exceeded as required')

# Type definitions in Python:
'''

Type hints are convinent in python as it allows to explicitly define the type of the 
variable using colon ':' and the return type of a function using '->'.

It is not necassary to define type as int , string , bool etc to get the hints on methods.

Type hints allows the programmer to get the hints on the methods can be used on the 
declared var or function.

'''
# example:

# variable type hint:

variable: int =12
'''variable.''' # this returns the methods on this

my_string: str='Zain'
'''my_string.''' #this returns the methods on this

# function type hint:

''' 
We can use the function type hints to indicate the function paramter types and the function
return type without using it we can also write code but when we have to revise or give the
code to someone else the programmer can easily read the function input types and return type.

'''
# example:

def sum(num1: int, num2: int) :

    return num1+num2

print(result:=sum(1,2))

# Dictionary Merge and Update:

'''
Python 3.10 allows us to merge and update the dictionaries in python.Dictionaries can be 
merged using '|' symbol.
'''
# example:

dict_1={'ali':1,'zain':2}
dict_2={'aoun':3,'ahmad':4}

print(dict_1|dict_2)

# Paranthesised Context Manager:

'''
We can also open the multiple files using a single with keyword in a paranthesis.

'''
# example:

'''with (
    open('file_1.txt') as myfile_1,
    open('file_2.txt') as myfile_2

):'''
    # here we can process the files and use the functions

# Exception Handling in Python:
'''
Sometimes we work on the programs and donot want that on the invalid entry of the value by the
user or something unexpected happened in a program would return a techical error so to avoid it
we usually use the try-except blocks.

Try Block: checks the code segement and runs it if expected behavior 
Except Block: executes when the code segment runs unexpectedly and here we can write the user-friendly
error message.

'''
#example:

try:

    number=int(input('Enter a number:'))
    # it checks if the integer is entered
except:
    # it runs if not an integer is entered
    print('Invalid value entered , Write the integer')

# Note: Even the program is crasshed if the code is written in except block it can print the message outside the block of except

# Raising the Exceptions:
'''
Sometimes we need to inform the user incase of the errors so we raise the errors.

Common exceptions or raising errors:
1.ValueError--> rasied when the value is inappropriate to the data type
2.TypeError--> raised when the value is not given according to the data type
3.KeyError--> raised when the key is missing in the dictionary
4.ZeroDivisionError--> raised when the value is divided by zero
5.IndexError--> raised when the index is out of range

'''
# example:

# contacts={
#     'Zain':92300000,
#     'Ali':92400000,
#     'Akbar':92560000,
#     'Asghar':92700000
# }
# input_contact=str(input('Enter the valid contact to search in the contact-book:'))
# if input_contact in contacts:
#     print(f'Contact is found {input_contact} and contact number is: {contacts.get(input_contact)}')
# else:
#     raise KeyError('Contact is not found!')
#print(contacts['Aoun']) # it is raising the key error so using exception


# Try with else keyword:
'''
In somecases, we want that if our code runs successfully in try block then we want to run a 
piece of code then we can use the else command so the code inside the else is executed when only the
try block passed.

'''
# example:
try:
    num=int(input('Enter a number:'))
except:
    raise TypeError('The entered number contains type problem!')
else:
    print('The number entered successfully and it is valid.')

# Try with finally keyword:
'''

In somecases, try is used with finally and it runs the code even try code is false.
It is used in functions where function block code return the values.

'''
# example:

def addition_(a:int,b:int)->int:

    try:
        a=int(input('Enter the first number:'))
        b=int(input('Enter the second number:'))   
        return a+b # this return keyword terminates the program here
    except:
        raise TypeError('Invalid sum of values !')

    finally:
        print('Here our programs ends! Buddy')


result_=addition_(1,2)
print(result_)

# if __name__=='__main__' in Python:
'''
Sometimes we want that once we have created a function or a module and we import it in another
file and donot want to use the function of that file then we use the if__name__=='__main__' 
here: __name__ returns the name of the file being ran if the function is called directly from the
current file then it sets __name__ to the __main__ string but if the function is imported into other
file then it sets __name__ to the name of that file where the function is being imported and donot runs
the function in that file.

'''

def hello_world():
    print('hello world')

if __name__ == '__main__':
    hello_world()
    print('This code is ran from the original file')

# global Keyword in Python:
'''
A global variable is declared outside the function and its scope is both inside and outside the function once
declared and sometimes we want to change the value of the global variable value inside the function so we use
'global' keyword.
'''
global_var=20
def global_test():
    global global_var
    global_var=80
    return global_var

result=print(global_test()) # value is changed to the 80 now 

# enumerate Function in Python:
'''
enumerate function adds a counter to an interable variable and returns it.

'''
# example:
list_=[1,2,3,4,5]
for index, item in enumerate(list_):
    print(index,item) # it would adds counter to the index and automatically moves through the list and put item value

# List Comprehensions:
'''
list comprehensions is an elegant way to create new lists using an existing list.

'''
# example:

my_list_2=[10,20,30,40,50]
# i want to create a new list that would contains the number smaller than 50 from my_list_2
my_list_new=[i for i in my_list_2 if i<50]
print(my_list_new)


