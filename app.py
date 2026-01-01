import tkinter as tk
from tkinter import messagebox
import requests # type: ignore
import matplotlib.pyplot as plt # type: ignore
from collections import defaultdict
from io import BytesIO

API_KEY = "b36c06ad41133323429312774d511b05"
UNIT = "metric"
APP_WIDTH = 380
APP_HEIGHT = 580


def get_weather():
    global UNIT

    city = city_entry.get().strip()
    if not city or city == "Enter city name":
        messagebox.showwarning("Input Error", "Please enter a city name")
        return

    try:
        current = requests.get(
            "https://api.openweathermap.org/data/2.5/weather",
            params={"q": city, "appid": API_KEY, "units": UNIT},
            timeout=10
        ).json()

        if current.get("cod") != 200:
            messagebox.showerror("Error", "City not found")
            return

        symbol = "°C" if UNIT == "metric" else "°F"

        temp_label.config(
            text=f"🌡️Temperature: {current['main']['temp']}{symbol}"
        )
        condition_label.config(
            text=f"☁️    Condition: {current['weather'][0]['main']}"
        )
        humidity_label.config(
            text=f"💧    Humidity: {current['main']['humidity']} %"
        )
        wind_label.config(
            text=f"💨    Wind Speed: {current['wind']['speed']} m/s"
        )

        forecast = requests.get(
            "https://api.openweathermap.org/data/2.5/forecast",
            params={"q": city, "appid": API_KEY, "units": UNIT},
            timeout=10
        ).json()

        forecast_text.delete("1.0", tk.END)
        forecast_text.insert(tk.END, "Daily Forecast:\n\n")

        daily = defaultdict(list)
        for item in forecast["list"]:
            date = item["dt_txt"].split(" ")[0]
            daily[date].append(item["main"]["temp"])

        dates, temps = [], []
        for date, values in list(daily.items())[:5]:
            avg = sum(values) / len(values)
            dates.append(date)
            temps.append(avg)
            forecast_text.insert(
                tk.END, f"{date} → Avg Temp: {round(avg, 1)}{symbol}\n"
            )

        show_graph(dates, temps, symbol)

    except Exception as e:
        messagebox.showerror("Error", f"Unable to fetch weather data\n{e}")


def toggle_unit():
    global UNIT
    UNIT = "imperial" if UNIT == "metric" else "metric"
    get_weather()


def show_graph(dates, temps, symbol):
    plt.figure(figsize=(5, 3))
    plt.plot(dates, temps, marker="o")
    plt.ylabel(f"Temperature ({symbol})")
    plt.xlabel("Date")
    plt.title("Daily Average Temperature")
    plt.tight_layout()
    plt.show()


root = tk.Tk()
root.title("Weather App")
root.geometry(f"{APP_WIDTH}x{APP_HEIGHT}")
root.resizable(False, False)

tk.Label(root, text="Weather App", font=("Arial", 16, "bold")).pack(pady=10)

city_entry = tk.Entry(root, width=30, justify="center")
city_entry.pack(pady=5)
city_entry.insert(0, "Enter city name")

tk.Button(root, text="Get Weather", command=get_weather).pack(pady=5)
tk.Button(root, text="Toggle °C / °F", command=toggle_unit).pack(pady=5)

temp_label = tk.Label(root, text="🌡️Temperature: --", font=("Arial", 11))
temp_label.pack()

condition_label = tk.Label(root, text="☁️    Condition: --", font=("Arial", 11))
condition_label.pack()

humidity_label = tk.Label(root, text="💧    Humidity: --", font=("Arial", 11))
humidity_label.pack()

wind_label = tk.Label(root, text="💨    Wind Speed: --", font=("Arial", 11))
wind_label.pack()

tk.Label(root, text="Forecast:", font=("Arial", 12, "bold")).pack(pady=10)

forecast_text = tk.Text(root, height=8, width=42)
forecast_text.pack()

root.mainloop()
