'''
In python,match case is an addition to python 3.10
it is similar to switch case in other programming languages.
.Match case statement generally consist of multiple cases and 
a default case and it is used to compare the value to the related
case if no cases match then default case is executed.

match case statement:

match variable:
    case value1:
        block code executed if variable==value1
    case value2:
        block code executed if variable==value2
    case value3:
        block code executed if variable==value3
    case _:(default case)
        block code executed if all cases are false

'''
#example1
age=int(input("Enter your age:"))
match age:
    case 18:
        print("You are eligible for vote")
    case 17:
        print("You are not eligible for vote")
    case _:
        print("You are not eligible for vote")
    