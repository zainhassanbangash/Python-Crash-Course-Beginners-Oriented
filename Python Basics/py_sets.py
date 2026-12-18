''' Python sets are unordered collections of unique elements
    Python sets are represented by {} curly braces
    Just like maths sets have same concept that it dissallows for 
    same elements means it should not be repeated.
    Sets are mutuable which means it allows for manipulation.
    Set methods:
    1.remove()
    2.clear()
    3.add()
    4.copy()
    5.intersection()
    6.union()
    7.pop()--> if no element given to be removed then it would remove randomly
'''
my_set={1,2,3,5}
print(my_set.remove(2))
print(my_set)
print(my_set.add(6))
print(my_set)
print(my_set.clear())
print(my_set)
