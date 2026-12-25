from tkinter import *
import requests

screen = Tk()
screen.geometry("500x500")
screen.title("server_test")

def test_server():
    resp = requests.get(url="http://127.0.0.1:5000")
    print(resp)
title = Label(screen, text = "Server Test", fg = "White", font = ("Arial",50))
title.pack()

btn = Button(screen,text="Test Server", command=test_server)
btn.pack()

screen.mainloop()