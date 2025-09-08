from tkinter import *
from datetime import date

window = Tk()

window.title("demo widow")
window.geometry("400x300")
l1 = Label(text = "Hello everyone",fg = "white",bg = "blue",width = 300,height = 1)
l2 = Label(text = "Enter your name",fg = "white",bg = "red")
e1 = Entry()
t1 = Text(height = 3)

def display():
    name = e1.get()
    m1 = "Hello " +name+ ".\n" 
    m2 = "Welcome to my application .\n Todays date :"
    t1.insert(END,m1)
    t1.insert(END,m2)
    t1.insert(END,date.today())
b1 = Button(text = "submit",fg = "white",bg = "orange",command=display)
l1.pack()
l2.pack()
e1.pack()
b1.pack()
t1.pack() 
window.mainloop()    

