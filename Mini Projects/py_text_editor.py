# creating the main window
import tkinter as tk
from tkinter import filedialog,messagebox
# option for new file
def new_file():
    text_area.delete('1.0',tk.END)

# option for opening an existing file using file dialog for location tracking
def open_file():
    file_path=filedialog.askopenfilename(defaultextension='.txt',filetypes=[('Text Files','*.txt')])
    if file_path:
        with open(file_path,'r') as file:
            text_area.delete('1.0',tk.END)
            text_area.insert(tk.END,file.read())

# option for saving a file
def save_file():
    file_path=filedialog.asksaveasfilename(defaultextension='.txt',
                                           filetypes=[('Text Files','*.txt')])
    if file_path:
        with open(file_path,'w') as file:
            file.write(text_area.get(1.0,tk.END))
            messagebox.showinfo('Info','Files saved successfully!')




screen_=tk.Tk()
screen_.title('Text Editor')
screen_.geometry('800x600')


# creating a file menu
menu=tk.Menu(screen_)
screen_.config(menu=menu)
file_menu=tk.Menu(menu)
menu.add_cascade(label='File',menu=file_menu)
file_menu.add_command(label='New',command=new_file)
file_menu.add_command(label='Open',command=open_file)
file_menu.add_command(label='Save',command=save_file)
file_menu.add_command(label='Exit',command=screen_.quit)
file_menu.add_separator()

# creating a text area 
text_area=tk.Text(screen_,wrap=tk.WORD,font=('Arial',18,'bold'))

# creating a vertical scroll bar 
scroll_bar=tk.Scrollbar(screen_,orient='vertical')
scroll_bar.pack(side="right", fill="y")
scroll_bar.pack(side=tk.RIGHT, fill=tk.Y)
text_area.pack(side=tk.LEFT, expand=True, fill=tk.BOTH)

# connecting widget with scrollbar
text_area.configure(yscrollcommand=scroll_bar.set)
scroll_bar.configure(command=text_area.yview)

screen_.mainloop()