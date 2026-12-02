import tkinter as tk
from tkinter import messagebox
import requests

window = tk.Tk()
window.title("Weather Application")
window.geometry("600x500")
window.configure(bg="#EAF4FF")

def get_weather():
    city = city_entry.get().strip()

    if city == "":
        messagebox.showwarning(
            "Missing City",
            "Please enter a city name."
        )
        return

    api_key = "d32098169fbc2db5dd949625b3f102e4"

    url = "https://api.openweathermap.org/data/2.5/weather"

    params = {
        "q": city,
        "appid": api_key,
        "units": "metric"
    }

    try:
        response = requests.get(url, params=params, timeout=10)
        data = response.json()

        if response.status_code != 200:
            messagebox.showerror(
                "Error",
                data.get("message", "Unable to fetch weather data.")
            )
            return

        temperature = data["main"]["temp"]
        humidity = data["main"]["humidity"]
        wind_speed = data["wind"]["speed"]
        condition = data["weather"][0]["description"]

        temperature_label.config(
            text=f"Temperature: {temperature} °C"
        )

        condition_label.config(
            text=f"Condition: {condition.title()}"
        )

        humidity_label.config(
            text=f"Humidity: {humidity}%"
        )

        wind_label.config(
            text=f"Wind Speed: {wind_speed} m/s"
        )

    except requests.exceptions.RequestException:
        messagebox.showerror(
            "Connection Error",
            "Could not connect to the weather service."
        )

    except KeyError:
        messagebox.showerror(
            "Data Error",
            "Unexpected data received from the API."
        )

heading = tk.Label(
    window,
    text="Weather Application",
    font=("Arial", 22, "bold"),
    bg="#EAF4FF",
    fg="#1F4E79"
)
heading.pack(pady=25)

city_label = tk.Label(
    window,
    text="Enter City Name:",
    font=("Arial", 12),
    bg="#EAF4FF",
    fg="#333333"
)
city_label.pack(pady=5)

city_entry = tk.Entry(
    window,
    width=30,
    font=("Arial", 13),
    bg="white",
    fg="#222222"
)
city_entry.pack(pady=10)

search_button = tk.Button(
    window,
    text="Search Weather",
    font=("Arial", 11),
    width=18,
    command=get_weather,
    bg="#4A90E2",
    fg="white",
    activebackground="#357ABD",
    activeforeground="white"
)
search_button.pack(pady=15)

weather_frame = tk.Frame(
    window,
    bg="#EAF4FF"
)
weather_frame.pack(pady=20)

temperature_label = tk.Label(
    weather_frame,
    text="Temperature: --",
    font=("Arial", 14),
    bg="#EAF4FF",
    fg="#1F4E79"
)
temperature_label.pack(pady=8)

condition_label = tk.Label(
    weather_frame,
    text="Condition: --",
    font=("Arial", 14),
    bg="#EAF4FF",
    fg="#333333"
)
condition_label.pack(pady=8)

humidity_label = tk.Label(
    weather_frame,
    text="Humidity: --",
    font=("Arial", 14),
    bg="#EAF4FF",
    fg="#333333"
)
humidity_label.pack(pady=8)

wind_label = tk.Label(
    weather_frame,
    text="Wind Speed: --",
    font=("Arial", 14),
    bg="#EAF4FF",
    fg="#333333"
)
wind_label.pack(pady=8)

window.mainloop()
