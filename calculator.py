from tkinter import *

screen = Tk()
screen.geometry("300x500")
screen.title("Calculator")
def entry_input(value):
    e1.insert(END,value)

def calculate():
    try:
        exp = e1.get()
        output = eval(exp)
        e1.delete(0,END)
        e1.insert(END,output)
    except Exception as e:
        e1.delete(0,END)
        e1.insert(END,f"Error: {e}")

def clear_input():
    inpt = e1.get()
    e1.delete(0,END)
    e1.insert(END,inpt[:-1])
    
e1 = Entry(screen)
e1.grid(row=0,column=0,columnspan=4)
buttons = [
    [7,8,9,"+"],
    [4,5,6,"-"],
    [3,2,1,"/"],
    [".",0,"*","="],
]
attachedFunction = lambda:print("defualt function")
for i in range(len(buttons)):
    for o in range(len(buttons[i])):
        if buttons[i][o] == "=":
            attachedFunction = calculate
        else: 
            attachedFunction = lambda value = buttons[i][o]: entry_input(value)
        button = Button(screen,text = str(buttons[i][o]),command=attachedFunction)
        button.grid(row=i+1,column=o,ipady = 10, ipadx = 13,padx = 2,pady = 2)
clr_button = Button(screen,text="Clear",command = clear_input)
clr_button.grid(row=5,column=0,ipady = 10, ipadx = 48,padx = 2,pady = 2,columnspan=4)

screen.mainloop() 