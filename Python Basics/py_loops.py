''' loop concept:
    imagine writing the numbers from 1-100 in a sequence using sequence 
    selection structure this task canbe tough so it can be done through repetition structure
    called loop in programming
    python consist of two loops:
    .for loop
    .while loop

'''
# for loop in python(above task)

''' range():
    is a keyword that prints the number in a given range from 0 to n-1
    always one less than the mentioned.
    range(start,stop,stepsize)
'''
print("The numbers from 1-100 are:")
for num in range(1,101):
    print(num) # numbers from 1-100

# while loop in python

''' sometimes we need to execute the block of code until a conditon remains true and
    for this while loop is used it evaluates a condition and check whether it is true 
    or false
'''
num=10
while(num>0):
    print(num)
    num-=1 # numbers from 10 to 1
print("Block of code terminated!")

# printing the contents of a list using while loop and for loop

# using for loop to retrive content
my_list=[1,"banana",2,"apple"]
for contents in my_list:
    print(contents)
print("contents printed successfully!")

# using while loop to retrive content
my_list_2=[1,"grapes",2,"oranges"]
content=0
while(content<len(my_list_2)):
    print(my_list_2[content]) # must use list_name before the iterable variable
    content+=1
print("items printed successfully!")

# for loop with else statement
''' sometimes for loop also comes with an else statment and it executes the 
    else statement code when the loop exhausts to print next thing
'''
my_list_3=[1,2,3,4]
for i in my_list_3:
    print(i)
else:
    print("No more to print!") # finally output produced

# break statement (THE LOOP KILLER)
'''
break statement is used when we have to exit from the loop and stop the execution
and forget the next iterations
'''
for my_num in range(1,11):
    if my_num==5: # i want to stop the loop till 5 so it prints from 1-4
        break
    print(my_num)

# continue statement
'''
continue statement is similar to the break statement but dfference is that it skips
the current iteration and continue the next iterations 

'''
for numbers in range(1,15):
    # i want to print from 1 to 14 and 10 shouldn't be there
    if numbers==10:
        continue
    print(numbers)

# pass keyword (not to return)
'''
sometimes we need to work with a loop without even printing something and needs to 
work on other thing and for convience we use pass keyword it passes it and we can work
in convinenet and work it on later.

'''
for h in range(1,4):
    pass # it doesnot work i can work it on later

start=1
while(start<10):
    # i am working on this now
    print(start)
    i+=1
