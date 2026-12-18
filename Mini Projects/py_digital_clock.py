import tkinter as tk
from time import strftime
# creating app screen

screen_=tk.Tk()
screen_.title('Digital Clock')
screen_.geometry('400x150')
screen_.maxsize(400,150)
screen_.minsize(400,150)

# creating a function that would display time
def show_time():
    string_time=strftime('%H:%M:%S %p \n %D')
    label.config(text=string_time)
    label.after('1000',show_time) # this will run function for after every 1000ms=1s to show updated time


label=tk.Label(screen_,font=('calibri',45,'bold'),background='black',foreground='yellow')
label.pack(anchor='center')
show_time()
# here this command runs an infinite loop to keep the screen open until user close it
screen_.mainloop()