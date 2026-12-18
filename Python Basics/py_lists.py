# Now we are moving towards our next topic which is list
'''

.List is generally a collection of elements of multiple data types means 
the elements can be of any type such as: integer,string,boolean etc.
.There are multiple methods used on list called list operations.
.list_name=[e1,e2,e3,......,en]
.List index starts from 0 to n-1.
.Lists are mutable which means that elements of a list can be changed after
it is created.

1.list.remove(element)
2.list.index(index)
3.list.sort()
4.list.count(element)
5.len(list)
6.list.pop(index) also removes the last element
7.list.append(element)
8.list.extend([e1,e2,e3]) extends the existing list with new elements
9.list.clear() removes all elements of a list and returns empty list
10.sum(list)
'''
# examples
my_list=[1,2,3,3,4,5,6,7]
print(len(my_list))
print(my_list.count(3))
print(my_list.index(3))
print(my_list.remove(5))
print(my_list)
print(my_list.pop(3))
print(my_list)
print(my_list.append(8))
print(my_list)
print(my_list.extend([9,10,11,12]))
print(my_list)
print(sum(my_list))
print(my_list.clear())
