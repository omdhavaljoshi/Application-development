from tkinter import *

screen = Tk()
screen.geometry("500x500")
screen.title("Student Login")

title = Label(screen, text = "Student Login", fg = "White", font = ("Arial",50))
title.pack()

input_1 = Entry(screen)
input_2 = Entry(screen)
input_1.pack(fill = "x",padx = 10,pady=10)
input_2.pack(fill = "x",padx = 10,pady=10)

btn = Button(screen,text="Log in")
btn.pack()

screen.mainloop()