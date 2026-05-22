import tkinter as tk 
import requests
import json

API_KEY = open("api_key.txt", "r").read().strip()

root = tk.Tk()
root.title("Weather App")
root.geometry("360x640") 
root.configure(cursor="circle")
root.configure(bg="#89CAE3")

label = tk.Label(root, text="Enter your Zip Code:", font=("Arial", 24), bg="#89CAE3", fg="white")
label.pack(pady=20)
entry = tk.Entry(root, font=("Arial", 18), width=20)
entry.pack(pady=20)
button = tk.Button(root, text="Get Weather", font=("Arial", 18), bg="#4CAF50", fg="white")
button.pack(pady=20)

result = tk.Button(root, text="", font=("Arial", 40), bg="#89CAE3", fg="white")
result.pack(pady=20)

def get_zip_code():
    zip_code = entry.get()
    zip_call = f"http://api.openweathermap.org/geo/1.0/zip?zip={zip_code}&appid={API_KEY}"

    try:
        response = requests.get(zip_call)
        if response.status_code == 200:
            data = response.json()
            lat = data['lat']
            lon = data['lon']
            print(f"Latitude: {lat}, Longitude: {lon}")
            weather_call = f"http://api.openweathermap.org/data/2.5/weather?lat={lat}&lon={lon}&appid={API_KEY}&units=imperial"
            weather_response = requests.get(weather_call)
            if weather_response.status_code == 200:
                weather_data = weather_response.json()
                result.config(text=f"{weather_data['main']['temp']}°F")
    except Exception as e:
        result.config(text="Error")



button.config(command=get_zip_code)
root.mainloop()
