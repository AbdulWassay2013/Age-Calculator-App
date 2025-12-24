from tkinter import *
from datetime import date
def get_age():
    birth_year = int(entry.get())
    age = date.today().year - birth_year
    label.config(text="Age: " + str(age))
root = Tk()
root.title("Age Calculator")
entry = Entry(root)
entry.pack()
button = Button(root, text="Calculate Age", command=get_age)
button.pack()
label = Label(root, text="Age:")
label.pack()
root.mainloop()
