from tkinter import *
import requests

screen = Tk()
screen.geometry("650x600")
screen.title("Wether App")
screen.configure(bg = "white")
URL = "https://api.openweathermap.org/data/2.5/weather"
API_KEY = "95d7f7df7d9327336f42b5a74ec768df"

def findweather():
    city = search_input.get().strip()
    parameters = {
        "appid":API_KEY,
        "q": city,
        "units":"metric"
    }
    resp = requests.get(url= URL,params=parameters)
    data = resp.json()
    print(data)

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
title = Label(header_frame, text = "Weather app",font=("Impact",25,"bold"),bg="#153a59")
title.pack(pady=15)

# Footer Frame -->
footer_text = Label(footer_frame, text = "Weather app by Om", bg = "#153a59", font=("Arial",10))
footer_text.pack()

# Search Frame -->
search_input = Entry(search_frame, width=30, font=("Arial", 15))
search_input.pack(pady = 20, ipadx = 10, ipady = 5)
search_btn = Button(search_frame, text = "Search", width = 15, highlightthickness=0, command = findweather)
search_btn.pack(ipadx= 5, ipady=10)

# Information Frame -->
temp_label = Label(information_frame, text="Temperature", font=("Arial",17),bg="white",fg="black")
temp_label.pack(padx=10,pady=5)
feels_like_label = Label(information_frame, text="Feels Like", font=("Arial",17),bg="white",fg="black")
feels_like_label.pack(padx=10,pady=5)
max_temp_label = Label(information_frame, text="Max Temperature", font=("Arial",17),bg="white",fg="black")
max_temp_label.pack(padx=10,pady=5)
min_temp_label = Label(information_frame, text="Min Temperature", font=("Arial",17),bg="white",fg="black")
min_temp_label.pack(padx=10,pady=5)
humidity_label = Label(information_frame, text="Humidity", font=("Arial",17),bg="white",fg="black")
humidity_label.pack(padx=10,pady=5)
sunrise_label = Label(information_frame, text="Sunrise", font=("Arial",17),bg="white",fg="black")
sunrise_label.pack(padx=10,pady=5)
sunset_label = Label(information_frame, text="Sunset", font=("Arial",17),bg="white",fg="black")
sunset_label.pack(padx=10,pady=5)
wind_speed_label = Label(information_frame, text="Wind Speed", font=("Arial",17),bg="white",fg="black")
wind_speed_label.pack(padx=10,pady=5)

screen.mainloop()