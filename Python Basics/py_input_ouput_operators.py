# now we are moving towards python input and output
''' For ouput we generally use print() function to display its contents
    sometimes we need to use variables inside the print statement so for that
    we use formatted string method or we can also separate varaiables through 
    commas
'''
# examples
my_name="zain"
my_age=18
print("HI ",my_name,"and my age is:",my_age)
# formatted string method
print(f"Hi myname is :{my_name} and my age is:{my_age}")

# now step dive into next topic which is py input
''' Sometimes we need to take the input from the user to perform 
    particular operation or return something and for this purpose
    we usually use py input() function and also it is stored in a
    specfic variable
    IMP NOTE: input() function always returns a string and print() also
    that's why we need to manually define the data type of that variable
    we are getting the data in such as: str,int,float,boolean
'''
# example
std_name=str(input("Enter your name:"))
print(f"Your name:{std_name} has been registered successfully!")

# now move towards arithmetic operators
''' Arithmetic operators are used to perform mathematical operations on numbers
    such as addition,subtraction,multiplication,division,modulus,exponentiation
    and floor division
    + : addition
    - : subtraction
    * : multiplication
    / : division--> returns the float value (quotient)
    % : modulus--> remainder of a number
    ** : exponentiation--> power of a number
    // : floor division-->converts the float to integer implicitly
'''
# example
print(1*3)
print(11/2)
print(11//2)
print(35%2)
print(2**3)
print(191+2)
print(100-10)
# now we are moving towards the next topic which is comparison operators
'''In python,Comparison operators are used to compare the two or more values
    and returns a boolean value which can be either True or False 1 or 0
    these comparison operators are generally used in conditional statements
    for comparing expressions.
    ==: equal to 
    !=: not equal to
    >=: greater than or equal to
    <=: less than or equal to
    >: greater than
    <: less than
'''
print(1==2)
print(1!=2)
print(2>=1)
print(10<=9)
print(1>3)
print(-1<-2)
# now we are moving towards logical operators
'''Logical operators are used when we have to make more than one comparison
    and it also returns True or False based on the result of the comparison
    logical and: and--> true if both true
    logical or: or--> true if one true
    logical not: not--> true if false and vice versa

'''
print((1==2)and (2==3))
print(not(1==2) and(90<30))
print((1<2)or(3>1))
# now we are moving towards our last topic which is assignment operators
'''Assignment operators are used to assign the values to a variable
    +=	Add and assign	x = x + n
    -=	Subtract and assign	x = x - n
    *=	Multiply and assign	x = x * n
    /=	Divide and assign	x = x / n
    //=	Floor divide and assign	x = x // n
    %=	Modulus and assign	x = x % n
    **=	Power and assign	x = x ** n
'''
x=10
n=2
x+=n
print(x)

