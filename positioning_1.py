from tkinter import *

screen = Tk()
screen.geometry("800x500")
screen.title("Positioning")

f1 = Frame(screen,bg="lightgray")
f1.pack(fill = "x")
f2 = Frame(screen,bg="red")
f1.pack()
# layout: pack,grid,plce
button_1 = Button(f1,text="File")
button_2 = Button(f1,text="Edit")
button_3 = Button(f1,text="Selection")
button_4 = Button(f1,text="View")

# button_1.pack(side="top",fill="both",expand=True)
# button_2.pack(side="left",fill = "both",expand=True)
# button_3.pack(side="bottom",fill="both",expand=True)
# button_4.pack(side="right",fill="both",expand=True)

button_1.pack(side="left")
button_2.pack(side="left")
button_3.pack(side="left")
button_4.pack(side="left")

screen.mainloop()