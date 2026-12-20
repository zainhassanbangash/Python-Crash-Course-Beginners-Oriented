# This is a random password generator application
import random
# creating a pass string of characters:
pass_string='ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789!@#$%^&*()-_=+[]{}|;:,.<>?/~`'
pass_string_upper='ABCDEFGHIJKLMNOPQRSTUVWXYZ'
pass_string_lower='abcdefghijklmnopqrstuvwxyz'
pass_string_digits='0123456789'
pass_string_specialcharacters=' !@#$%^&*()-_=+[]{}|;:,.<>?/~`'' '
# creating a menu for password generation selection
menu="""
1.Uppercase
2.Lowercase
3.Digits
4.Special characters
5.Mixed
"""
print(menu)

# creating a function of user choice of pass length

def custom_length():
    clength=int(input('Enter your choice of pass characters:'))
    return clength

# creating a function for upper case 
def upper_case():
            password=''
            for pass_length in range(custom_length()):
            
                random_index= random.randint(0,len(pass_string_upper)-1)
                password+=pass_string_upper[random_index]
            print('The created password with upper case letters is :',password)
      
# creating a function for lower case
def lower_case():
    password=''
      
    for pass_length in range(custom_length()):
            
                random_index= random.randint(0,len(pass_string_lower)-1)
                password+=pass_string_lower[random_index]
    print('The created password with upper case letters is :',password)

# creating a function for digits
def digits():
       
        password=''
             
        for pass_length in range(custom_length()):
                   
            random_index= random.randint(0,len(pass_string_digits)-1)
            password+=pass_string_digits[random_index]
        print('The created password with upper case letters is :',password)

# creating a function for mixed characters
def mixed_characters():
             
        password=''
             
        for pass_length in range(custom_length()):
                   
            random_index= random.randint(0,len(pass_string)-1)
            password+=pass_string[random_index]
        print('The created password with upper case letters is :',password)
      
       
# creating a function for special characters
def special_characters():
    password=''
                          
    for pass_length in range(custom_length()):           
        random_index= random.randint(0,len(pass_string_specialcharacters)-1)
        password+=pass_string_specialcharacters[random_index]
    print('The created password with upper case letters is :',password)
      
def user_choice():

    choice=input('Enter your choice:')
    if choice=='1':
          upper_case()
        
    elif choice=='2':
          lower_case()

    elif choice=='3':
          digits()

    elif choice=='4':
          special_characters()

    elif choice=='5':
          mixed_characters()
    else:
        print('Invalid Choice')
          
user_choice()
