# Object-Oriented-Programming
'''
There are several ways or styles of writing the programs and one of which is an 
object oriented programming.It is a style of programming where the programs are 
written inform of objects and classes.This method involves the real-world scenarios
in our programming making the problem more simpler and easier to understand.

We have already discussed about functional approach where we used functions to solve
the problems.

It primarly focuses on DRY principle (don't repeat yourself) means don't repeat the code
but use te template to avoid it.

Classes: a class is a blank template or blue-print and contains information used to create objects a class just contains
the placeholders when not filled with data but if data is filled it is called objects.

Example-1:
When Enginners need to build a house they first make its map and save this map for building
the same design house for future, so here the map acts as a blueprint used to create multiple houses.

Example-2:
When filling up the form for examination we are being provided the blank empty form where only placeholders
such as name,class,board,father name,cnic etc are written and it acts as a class when not filled up but canbe
used to fillup the forms of different students.

'''
# Creating a Class

class Student:
    rollno='121'
    subject='ics'

student1=Student()
student1.name='zain'
print(student1.name,student1.rollno)

# Modeling a problem in OOPs:
'''
In simple way: Class--> Nouns --> classified
               Attributes--> Adjectives --> quality of objects
               Methods--> Verbs --> function of objects

'''
# Class Attributes:
'''
Class Attributes: The attributes or adjectives that belongs to a specific class are called
as class attributes.
Here rollno,subject are class attributes.

'''
# Object Attributes:
'''
Object Attributes: The attribute or data that is only realted to the object of the class is 
known as object attribute.
Here name is an object attribute of the class Student.

'''
# Instance Vs. Class Attributes:
'''
It is to be noted that intstance attributes always take preference over the class attributes when 
retrival or data assignment.

'''
# example:

class MobilePhone:
    version='android'
    storage='128gb'
    ram='8gb'
    camera='50mp'

mobile_1=MobilePhone() # object created 
mobile_1.name='Samsung'# instance attribute
mobile_1.storage='256gb' # here instance attribute takes preference over the class attribute which is 'storage'
print(mobile_1.name,mobile_1.storage)

# Self parameter:
'''
In python, self parameter refers to the particular object or instance on which method is working on

'''
# example:

class Desktop:
    type_desktop='laptop'
    ssd='256gb'
    ram='8gb'
    gpu='nividia 2 gb'

    def display_info_greet(self):
        print(f'thanks for checking! this is :{self.name}')


desktop_1=Desktop()
desktop_1.name='toshiba'
desktop_1.display_info_greet()

# Static Method:
'''
If we want that our function used in a class donot use the self parameter when it donot 
use any class attributes then we declare it as a static method.

'''
# example:

class Employee:
    salary='500000'
    p_lang='python'
    exp='5 years'
    @staticmethod
    def greet():
        print("Hello thanks for reaching us!")

user_1=Employee()
print(user_1.salary)
user_1.greet()

# __init__ Constructor:
'''
__init__ constructor is mostly used method also known as dunder method because it starts and
ends at double underscore '__' and this a special type of method which is called automatically. 

Python's __init__ method automatically creates and assigns instance attributes whenever a new object
is instantiated from a class

Therefore, we don't need to create the instance attributes manually instead we can use the constructor.
'''
# example:
class Employee:
    salary='500000'
    p_lang='python'
    exp='5 years'
    def __init__(self,name,p_lang,exp):
        self.name=name
        self.p_lang=p_lang
        self.exp=exp
        print(f'The user {name} with {exp} is expertised in {p_lang}')

    @staticmethod
    def company_greet():
        print("Welcome to TechEx")


user_1=Employee('Zain','Python','8 years')
user_1.company_greet()

# OOPs Pillars:

'''
There are generally four 4 pillars of OOPs:
1.Abstraction
2.Polymorphism
3.Encapsulation
4.Inheritance

'''

# Inheritance:
'''
Inheritance means using the code of the previous class to create a new class
that will have the previous class-attributes and methods or new ones.

Parent and Child classes:

The class from which we use the code is known as 'parent class' and the class
created from it having own data or methods is known as 'child class'.

Example:
A newly born baby may inherit few attributes from their parents such as: skin color,
eyes color,hair color,smile etc and methods such as: walk,speak, etc and may have own
attributes or methods such as: vocals, sitting style, behavior etc.

'''

# example (Single Inheritance):

class Animal:
    def __init__(self,animal_name,color):
        self.animal_name=animal_name
        self.color=color

        print(f"This is the {animal_name} and its color is: {color}")
    
    @staticmethod
    def say(speak):
        print(f'It is saying {speak}')

    

# now creating a child class or inherited class

class AnimalTraits(Animal):#---> the inherited class from the Animal
    def __init__(self,food,animal_name):
            self.food=food
            self.animal_name=animal_name
            
    def eat(self):
        print(f'This {self.animal_name} eats {self.food}')

# creating the objects for it

animal_1=Animal('dog','brown')
animal_1.say('bow-wow')
animal_1=AnimalTraits('canines','dog')
animal_1.eat()

# Types of Inheritance:
'''
1.Single Inheritance
2.Multi Inheritance
3.Multilevel Inheritance

'''
# Mullti Inheritance:
'''
Multi inheritance means a child class uses the code of more than two parent classes

'''
# example:

class Printer:
    # this is a parent class 1
    def print_document(self,text):
        print(f"Printing{text}")

class Scanner:
    # this is a parent class 2
    
    def scan_document(self):
        print('Scanned document!')

    
class AllInOnePrinter(Printer,Scanner):
    # this is a child class-2 which inherits from above both classes
    pass

# creating the object and printing the results:

printingdoc_1=AllInOnePrinter()
printingdoc_1.print_document('Homework')
printingdoc_1.scan_document()

# Multi-level Inheritance:
'''
Multi-level inheritance is a type of inheritance in which a child inherits from
parent and then the new child is created from the created child.

                    parent
                    |______>child-1
                            |_______>child-2
                    
'''
# example:

class Device:
    # this is a parent class
    def power_on(self):
        print('This Device is On')

class Printer(Device):
    # this is a child class that inherits from the upper class
    def print_document(self,text):
        print(f'Printing: {text}')

class ColorPrinter(Printer):
    # this is another child class that inherits from the above class Printer
    def print_color_document(self, text):
        print(f"Printing in color: {text}")

# now creating a color printer object to call all three methods

printer_1=ColorPrinter()
printer_1.power_on()
printer_1.print_document('Document printed')
printer_1.print_color_document('Document printed')

# Super method super():
'''
In some cases we need to call the functions of a super class (parent class) in a 
derived class then we use the super method and used to call methods,properties and 
constructors.

'''
# example:
print('***************Welcome to Our E-commerce Platform********************')
class Order:
    def __init__(self,item_name,unit_price,quantity):
        print('Order is being called')
        self.item_name=item_name
        self.unit_price=unit_price
        self.quantity=quantity
    def calculate_total(self):
        return self.unit_price * self.quantity
class ExpressOrder(Order):
    def __init__(self, item_name, unit_price, quantity, express_fee):
        self.item_name=item_name
        self.unit_price=unit_price
        self.quantiy=quantity
        self.express_fee=express_fee       
        # using super method to call order init
        super().__init__(item_name,unit_price,quantity)
    
    def calculate_total(self):
        total_=super().calculate_total()
        if self.quantity>=5:
            total_ = total_ - (total_ * 10 / 100) # for discount
        return total_ + self.express_fee
    
order1 = ExpressOrder("Wireless Mouse", 25.0, 2, 10.0)
print(order1.calculate_total())

# Class method Decorator 

'''
Sometimes we want to access the class attributes instead of the object attributes
or bound the function to the class only instead of object of the class then we use 
the class method decorator.

'''
# example:

class Videos:

    video_type='Entertainment'
    video_length='Shorts'
    # as it only access the object data or method

    @classmethod
    # now it shows the class attributes only
    def show_video_data(cls):
        print(f'Your video type is: {cls.video_type}and video length is : {cls.video_length}')

video_1=Videos()
video_1.show_video_data()

video_1.video_length='Videos'
video_1.show_video_data() # prints the Videos as video length

# if i want that the function shows only class attribute then i can bound the class and its objects to only use the class poperties

# Property attributes:
'''
Property attributes are used when we want that an attribute should act like a method
these property attributes are: Getter( used to get the attribute), Setter(used to set the attribute)
Delter( used to delete the attribute )

These property attributes are convienent especially when we want to add the addtitional logic to the 
methods 
'''
# example:
class Rectangle:
    # defining the constructor for objects
    def __init__(self, width, height):
        self._width = width # here width and height are encapsulated
        self._height = height

    @property # decalring that width attribute is now as a function
    def width(self):
        return f"{self._width:.1f}cm"

    @property # decalring that height attribute is now as a function
    def height(self):
        return f"{self._height:.1f}cm"

    @width.setter # this would set the new width
    def width(self, new_width):
        if new_width > 0:
            self._width = new_width
        else:
            print("Width must be greater than zero")

    @height.setter # this would set the new height
    def height(self, new_height):
        if new_height > 0:
            self._height = new_height
        else:
            print("Height must be greater than zero")

    @width.deleter # this would delete the width
    def width(self):
        del self._width
        print("Width has been deleted")

    @height.deleter # this would delte the height
    def height(self):
        del self._height
        print("Height has been deleted")

# passing the values
rectangle = Rectangle(3, 4)

# Operator Overloading:
'''
In python, every thing is a class as integer is also a class, float and string etc are classes
so we can't use the operators directly on the objects we use the specific methods on it

'''
# example:

class Operation:

    def __init__(self,n):
        self.n=n
    # now using __add__ dunder method for it
    def __add__(self,other): # n1.__add__(n2)
        return self.n + other.n

# this is not allowed directly

n1=Operation(1)
n2=Operation(2)
print(n1+n2) # this cannot be done

# that's it done with it much required for the projects
