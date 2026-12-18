''' we have already covered strings now we are moving towards our next topic
    and here we we deeply dive into strings and type conversions.
'''
# string contains characters and each character has a unique unicode
my_string="h"
print(my_string)
'''For checking the unicode we use command ord() for it it tells its
    ASCII value'''
print(ord(my_string))
# string indexing 
'''since the string stores the characters and each character has its index
    the index starts from 0-->n-1 from left to right while -1--->n-1 from right
    to left 
'''
my_string='Hello Zain'
print(my_string[4],my_string[6],my_string[-1])

# String Slicing 
'''String slicing is an important concept in py when we are dealing with strings
    and we want some portion of characters then we use this method
    its basic syntax is: string_name[start_index:stop_index+1:steps]
'''
this_string="COLLEGE"# slice the portion to:CLEE
'''C O L L E G E
    0 1 2 3 4 5 6
    -7 -6 -5 -4 -3 -2 -1
    important note: There is also a default string slicing 
    string_name[0:stop_index+1:1]
    '''
print(this_string[0:7:2])

# Type Conversion 
''' We can also convert data from one type to another this is called type conversion
    we can convert integer value to string--> str()
    we can also convert float value to integer--> int()
    we can also convert string if it only contains valid integers
'''
string_1="12" # string to float
store=float(string_1)
print(store)

val_1=1234
val_2=12.4
val_3=True
a= str(val_1)
print(a)

val_4=bool(val_1)
print(val_4)


