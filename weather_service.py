import requests
import pandas as pd
import os
from datetime import datetime
from io import BytesIO

class WeatherService:
    def __init__(self):
        # Retrieve API key from environment variable as in the original code
        self.api_key = os.environ.get("current_weather_data")
        self.csv_file = "py-project-three/weather_forcast.csv"
        self.base_url = "https://api.openweathermap.org/data/2.5/weather"
        self.icon_base_url = "https://openweathermap.org/img/wn/"

    def get_weather(self, city_name):
        """
        Fetches weather data for a given city.
        Returns a dictionary with weather details or raises an Exception/Returns None on error.
        """
        if not self.api_key:
            return {"error": "API Key is missing. Set 'current_weather_data' env variable."}

        try:
            params = {
                "q": city_name,
                "appid": self.api_key,
                "units": "metric"  # Direct metric units from API
            }
            response = requests.get(self.base_url, params=params)
            data = response.json()

            if data.get("cod") != 200:
                return {"error": data.get("message", "Unknown error")}

            # Parse data
            weather_report = {
                "city": data["name"],
                "country": data["sys"]["country"],
                "temp": data["main"]["temp"],
                "description": data["weather"][0]["description"].capitalize(),
                "humidity": data["main"]["humidity"],
                "wind_speed": data["wind"]["speed"],
                "icon_code": data["weather"][0]["icon"],
                "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            }
            return weather_report
        except Exception as e:
            return {"error": str(e)}

    def get_icon_data(self, icon_code):
        """
        Fetches the icon image data from OpenWeatherMap.
        """
        try:
            url = f"{self.icon_base_url}{icon_code}@2x.png"
            response = requests.get(url)
            if response.status_code == 200:
                return response.content
        except Exception as e:
            print(f"Error fetching icon: {e}")
        return None

    def save_to_history(self, weather_data):
        """
        Saves the weather report to CSV.
        """
        if "error" in weather_data:
            return

        new_data = {
            "Date & Time": [weather_data["timestamp"]],
            "City Name": [weather_data["city"]],
            "Temperature (°C)": [weather_data["temp"]],
            "Weather Description": [weather_data["description"]],
            "Humidity (%)": [weather_data["humidity"]],
            "Wind Speed (kmph)": [weather_data["wind_speed"]]
        }
        
        df = pd.DataFrame(new_data)
        
        # Ensure directory exists
        os.makedirs(os.path.dirname(self.csv_file) if os.path.dirname(self.csv_file) else ".", exist_ok=True)

        if os.path.exists(self.csv_file):
            try:
                # Try reading with different encodings if needed, but utf-8 is standard
                existing_df = pd.read_csv(self.csv_file) 
                updated_df = pd.concat([existing_df, df], ignore_index=True)
            except:
                 updated_df = df
        else:
            updated_df = df
            
        updated_df.to_csv(self.csv_file, index=False, encoding='utf-8')

    def get_history(self):
        """
        Returns the history DataFrame or Empty if not exists.
        """
        if os.path.exists(self.csv_file):
            try:
                return pd.read_csv(self.csv_file)
            except:
                return pd.DataFrame()
        return pd.DataFrame()
