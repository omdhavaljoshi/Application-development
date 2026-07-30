# tkinter

# Calculator app
# Notepad app
# video player, music player
# wether app
# ai image generator app
# utility app

from tkinter import *

def add():
    num_1 = e1.get()
    num_2 = e2.get()
    result.config(text = int(num_1)+int(num_2))
def subtract():
    num_1 = e1.get()
    num_2 = e2.get()
    result.config(text = int(num_1)-int(num_2))
def multiply():
    num_1 = e1.get()
    num_2 = e2.get()
    result.config(text = int(num_1)*int(num_2))
def divide():
    num_1 = e1.get()
    num_2 = int(e2.get())
    result.config(text = int(num_1)/int(num_2))
screen = Tk()
screen.geometry("500x900")
# screen.resizable(True,True)
screen.title("First window")

# Label -->
l1 = Label(screen,text="This is a label1",fg="RED",bg = "black",font=("Arial",40))
l1.pack(padx = 10, pady = 10, ipadx = 10, ipady = 10)
l2 = Label(screen,text="This is a label2",fg="RED",bg = "black",font=("Arial",40))
l2.pack(padx = 10, pady = 10, ipadx = 10, ipady = 10)
result = Label(screen,text="",fg="RED",bg = "black",font=("Arial",40))
result.pack(padx = 10, pady = 10, ipadx = 10, ipady = 10)

# Entry -->
e1 = Entry(screen)
e1.pack(pady=20)
e2 = Entry(screen)
e2.pack(pady=20)

# buttons -->
# b1 = Button(screen,text="click me",command=f1)
# b1.pack()
add_btn = Button(screen, text = "add", command = add)
subtract_btn = Button(screen, text = "subtract", command = subtract)
multiply_btn = Button(screen, text = "multiply", command = multiply)
divide_btn = Button(screen, text = "divide", command = divide)
add_btn.pack(pady=20)
subtract_btn.pack(pady=20)
multiply_btn.pack(pady=20)
divide_btn.pack(pady=20)

screen.mainloop()

# 2 entry area
# create multiple buttons like add, subtract, muliplication, division