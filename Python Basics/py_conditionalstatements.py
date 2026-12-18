'''
.Conditional statements: In python are the selection structures that are used to make 
decision (Y/N) based on the expression evaluated.
.In python,commonly used conditional statements are: if-else,if-elif-else,if statement.
.If the condition is true the code of block within the statement is executed otherwise
it skips to next and if it is false then it exits from the block of code.

if statement:

if condition:
    code

if-else statement:

if condition:
    block code executed if true
else:
    block code executed if condition is false

if-elif-else statement :

    it is generally used when we have multiple conditions 

if condition1:
    block code executed if condition1 is true
elif condition2:
    block code executed if condition2 is true
elif condition3:
    block code executed if condition3 is true
else:
    block code executed if all conditions are false

'''
#example1
age=18
if age>=18:
    print("You are eligible for vote")
else:
    print("You are not eligible for vote")
#example2
user_balance=50000

if user_balance>=90000:
    print("Higher balance bro")
elif user_balance==50000:
    print("Medium balance bro")
elif user_balance<50000:
    print("Lower balance bro")
else:
    print("Work hard to earn more bro")