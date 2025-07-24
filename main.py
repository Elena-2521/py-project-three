#Python Project: 3  "Weather Forcast Pyhton App"
# (Version-3)
#Used "pandas" for storing Weather Report to csv file
import requests
import os
from datetime import datetime
import pandas as pd

city_name = input("Enter the name of city: ").lower()
api_key = os.environ["current_weather_data"]

api_req_link = f"https://api.openweathermap.org/data/2.5/weather?q={city_name}&appid={api_key}"

api_response = requests.get(api_req_link)
json_response = api_response.json()

# print(json_response)

if json_response["cod"] == '404':
    print(f"Invalid city: {city_name}. Please check your city name.")
    exit()


#Date and Time
now = datetime.now()
formatted_time = now.strftime("%Y-%m-%d %H:%M:%S")
city_temp_cel = round(((json_response["main"]["temp"]) - 273.15),2)
weather_descp = (json_response["weather"][0]["description"]).capitalize()
city_humid = json_response["main"]["humidity"]
city_wind_speed = json_response["wind"]["speed"]
    
print("----------------------------------------------------------------")
print(f"Weather Forcast of \"{city_name.capitalize()}\" at {formatted_time}")
print("----------------------------------------------------------------")

print(f"Temperature : {city_temp_cel}°C")
print(f"Weather Explained : {weather_descp}")
print(f"Humidity : {city_humid}%")
print(f"Wind Speed : {city_wind_speed}kmph")
print(f"Date and Time: {formatted_time}")

print("----------------------------------------------------------------")

#Dictionary of data
data = {
    "Date & Time" : [formatted_time],
    "City Name" : [city_name.capitalize()],
    "Temperature (°C)" : [city_temp_cel],
    "Weather Description": [weather_descp],
    "Humidity (%)" : [city_humid],
    "Wind Speed (kmph)" : [city_wind_speed]
}
#Using pandas
csv_file = "py-project-three/weather_forcast.csv"
data_frame = pd.DataFrame(data)
if os.path.exists(csv_file):
    existing_df = pd.read_csv(csv_file, encoding="ANSI")
    updated_df = pd.concat([existing_df, data_frame], ignore_index= True)
else:
    updated_df = data_frame
updated_df.to_csv(csv_file, index= False, encoding='utf-8')
print(f"Weather report saved into \"{csv_file}\"")

