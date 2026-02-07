# Weather Forecast App Pro
# Version 4.0 - GUI Edition
import tkinter as tk
from gui import WeatherApp
import os

if __name__ == "__main__":
    # Ensure API Key is set
    if not os.environ.get("current_weather_data"):
        print("WARNING: 'current_weather_data' environment variable not found. App may not function correctly.")
    
    root = tk.Tk()
    app = WeatherApp(root)
    root.mainloop()

