from tkinter import *

screen = Tk()
screen.geometry("300x500")
screen.title("Calculator")

e1 = Entry(screen)
e1.grid(row=0,column=0,columnspan=4)
buttons = [
    [7,8,9,"+"],
    [4,5,6,"-"],
    [3,2,1,"/"],
    [".",0,"*"],
]
for i in range(len(buttons)):
    for o in range(len(buttons[i])):
        button = Button(screen,text = str(buttons[i][o]))
        button.grid(row=i+1,column=o,ipady = 10, ipadx = 13,padx = 2,pady = 2)

screen.mainloop()