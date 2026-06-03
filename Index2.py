from tkinter import *
from tkinter import messagebox

kitty = Tk()
kitty.geometry("200x200")

def msg():
    messagebox.showinfo("Alert", "Stop! Virus Found!")


button = Button(kitty, text="Scan for Viruses", command=msg)
button.place(x=40, y=80)

kitty.mainloop()
