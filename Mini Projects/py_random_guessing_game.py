# python random number guessing game
'''
**************Rules for the game*********************

1.user would be given only 3 choices from which user have to guess a correct number
from their own range choice 
2.if user correctly guess the number the user would be given 100 points and will won the
match otherwise user will be get 0 point and on cheating he will get -100 points

**************Enjoy the game*************************
'''

import random

number_1=int(input("Enter a start-number of your choice:"))
number_2=int(input("Enter an end-number of your choice but it shouldnot be an increment in previous:"))
def cheat_point(cheatpoint=-100):
    print("You got:",cheatpoint,"points")

def max_points(maxpoint=100):
     print("You got:",maxpoint,"points")

def loose_point(loosepoint=0):
     print("You got:",loosepoint,"points")

if number_2 == number_1+1:
     print("You cheated the game!")
     cheat_point()
     number_1=int(input("Enter a start-number of your choice:"))
     number_2=int(input("Enter an end-number of your choice but it shouldnot be an increment in previous:"))


user_guess=int(input(f"Guess a number from {number_1} to  {number_2}: "))
     
random_number=random.randint(number_1,number_2)

if random_number==user_guess:
    print("You won the match the correct guess was:",random_number)
    max_points()
else:
    tries=1
while tries<=3:    
    user_guess=int(input(f"Guess a number again from {number_1} to {number_2}: "))
    if random_number==user_guess:
        print(f"You won the match in {tries} trie(s) the correct guess was:",random_number)
        max_points()
        break
    tries+=1

else:
        print("You loose the match,the correct guess was:",random_number)
        loose_point()