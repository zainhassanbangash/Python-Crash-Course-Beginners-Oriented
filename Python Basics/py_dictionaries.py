'''
    .Python dictionaries are game changing data structures in python .Dictionaries
    acts a contact book where each contact name is unique and it has a value which
    is its location,phone number etc.
    .Each key acts as a label and has a value.(key-value pair)
    .It allows easier retrival of data and traversal from key acting as index.
    .The key-value canbe of any type.
    .Dictionaries are mutuable because it allows manipulation through some methods.

    .SYNTAX:
    dictionary_name={key:value,key:value,......}
    
    .METHODS:
    1.pop()
    2.get()--> used to get the value for a specific key returns user-friendly error when
    element not found
    3.clear()
    4.keys()--> return all keys of a dictionary
    5.items()--> return the key-value pairs inform of tuples
    6.del dict_name['key']-->deltes the specific key-value pair

'''
#example
my_dict={
    'Usman':80,
    'Ahmad Hassan':99,
    'Ibrahim':87,
    'Zaryab':100,
    'Moteeb':97,
    'Arslan':90
}
#applying methods

my_dict['AbdulHadi']=99
print(my_dict)

del my_dict['Usman']
print(my_dict)

print(my_dict.keys())

print(my_dict.items())

print(my_dict.get('Ibrahim'))

print(my_dict.clear())