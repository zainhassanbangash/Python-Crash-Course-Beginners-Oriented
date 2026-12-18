'''
Python File Handling:

Whenever we write a python file and works on it and execute it and after we exit
the program the data which is temporarily stored in RAM(random access memory ) is
vanished and doesnot remain persistent because RAM is a volatile memory

If we want to store the data then we use the concept of file handling and store the
file in a permanent storage device which maybe HDD or SSD.

File: a file is a container that stores the data in a permanent storage device and
we can interact through these files using python file handling concept to either read
from it or write in it.

Use Case: When running video games on PC we often progress in levels and once we exit
the game the game developers ensure that the game levels,achivements etc are recorded
so that it donot frustate the user and it uses the concept of file handling.

Types of Files: Files are having generally 2 types:
1. Text files (.txt,.py)
2. Binary files (.mp3,.jpg)

'''
# reading a file

my_file= open('file_handling_work.txt') # here open command is used to open a particular file

contents=my_file.read() # read function reads the contents of a file
print(contents)
my_file.close() 
''' once we are done with the file we have to close it 
 so that it releases space in the memory and ensures any changes remains saved 
 and also it can be easily accessed in other program file for usage'''

# open() function 
''' open() function generally takes two parameters one is the file directory/location
and the other it the mode to be performed on it.By default the mode of operation is read'r'
'''
# writing on a file
my_file= open('file_handling_work.txt','w')
content_=my_file.write("hi keep going!") # write() function erases the content of previous file and write new to it
print(content_)
my_file.close()
# Note: If no file is created but we have written its name then it creates a new file using open() when on a write mode

# reading multiple lines from a file

my_file=open("file_handling_work_2.txt")
content__=my_file.readlines() # readlines() function return the lines in a list format 
print(content__)
my_file.close()

# reading individual lines from a file

my_file=open('file_handling_work_2.txt')
line1=my_file.readline()
print(line1) # this would print the first line of the file 
line2=my_file.readline()
print(line2) # this would print the second line of the file 
line3=my_file.readline()
print(line3) # this would print the third line of the file 

# appending on a file
my_file=open('file_handling_work_2.txt','a')
new_line=my_file.write('i am currently in first semester')
print('line added successfully')
my_file.close()

# with statement with file
'''
with statement is generally used when we don't want to close the file explicitly
so for this we use with statement

'''
with open('file_handling_work.txt') as _file_:
    print(_file_.read())
