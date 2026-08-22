from tkinter import *

screen = Tk()
screen.geometry("650x600")
screen.title("Wether App")
screen.configure(bg = "white")

# Frames -->
header_frame = Frame(screen, bg = "#153a59")
header_frame.pack(fill = "x")
search_frame = Frame(screen, bg = "navy blue")
search_frame.pack(fill = "both",expand=True)
information_frame = Frame(screen, bg = "navy blue")
information_frame.pack(fill = "both", expand = True)
footer_frame = Frame(screen, bg="#153a59")
footer_frame.pack(fill = "x")

# Header Frame -->
title = Label(header_frame, text = "Weather app",font=("Impact",25,"bold"),bg="#153a59")
title.pack(pady=15)

# Footer Frame -->
footer_text = Label(footer_frame, text = "Weather app by Om", bg = "#153a59", font=("Arial",10))
footer_text.pack()

# Search Frame -->
search_input = Entry(search_frame, width=30, font=("Arial", 15))
search_input.pack(pady = 20, ipadx = 10, ipady = 5)
search_btn = Button(search_frame, text = "Search", width = 15, highlightthickness=0)
search_btn.pack(ipadx= 5, ipady=10)

# Information Frame -->
temp_label = Label(information_frame, text="Temperature", font=("Arial",17), bg="navy blue")
temp_label.pack(padx=10,pady=5)

screen.mainloop()