from tkinter import *
import requests

screen = Tk()
screen.geometry("650x600")
screen.title("Wether App")
screen.configure(bg = "white")

URL = "https://freedictionaryapi.com/api/v1/entries/en/"

def call_api():
    word = search_input.get().strip()
    response = requests.get(url=f"{URL}{word}")
    data = response.json()
    print(data)
    definition_label.config(text=data["entries"][0]["senses"][0]["definition"])

# Frames -->
header_frame = Frame(screen, bg = "#153a59")
header_frame.pack(fill = "x")
search_frame = Frame(screen, bg = "white")
search_frame.pack(fill = "x",ipadx = 20,ipady=20)
information_frame = Frame(screen, bg = "white")
information_frame.pack(fill = "both", expand = True)
footer_frame = Frame(screen, bg="#153a59")
footer_frame.pack(fill = "x")

# Header Frame -->
title = Label(header_frame, text = "Dictionary",font=("Impact",25,"bold"),bg="#153a59")
title.pack(pady=15)

# Footer Frame -->
footer_text = Label(footer_frame, text = "Dictionary by Om", bg = "#153a59", font=("Arial",10))
footer_text.pack()

# Search Frame -->
search_input = Entry(search_frame, width=30, font=("Arial", 15))
search_input.pack(pady = 20, ipadx = 10, ipady = 5)
search_btn = Button(search_frame, text = "Search", width = 15, highlightthickness=0, command = call_api)
search_btn.pack(ipadx= 5, ipady=10)
definition_label = Label(information_frame, text = "")
definition_label.pack(padx=5, pady=5)

screen.mainloop()