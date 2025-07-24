# #This is about how to save secret information in Environment Variables 
# #And then use it in python (via os module) without sharing it with anyone else

# import os

# my_email = os.environ["my_email"]
# my_password = os.environ["my_password"]

# print(f"My email = {my_email}")
# print(f"My password = {my_password}")

# #For testing this out, we will just save some random (unreal) email, and password
# #in Environment Variable and check out the output 

# #We tried, and it works
# #Now we can store some real secret info (like an API key) in env and then do rest of our work

##Practice 

import requests
import os
from datetime import datetime
import pandas as pd
import csv

city_name = input("Enter the name of the city: ").capitalize()
api_key = os.environ["current_weather_data"]
api_link = f"https://api.openweathermap.org/data/2.5/weather?q={city_name}&appid={api_key}"
api_response = requests.get(api_link)
json_response = api_response.json()

if json_response["cod"] == "404":
    print(f"Invalid city: {city_name}, plz enter a valid city name.")

now = datetime.now()
formatted_time = now.strftime("%Y-%m-%d %H:%M:%S")
city_temp = round(((json_response["main"]["temp"])-273.15), 2)
weather_detail = (json_response["weather"][0]["description"]).capitalize()
humidity = json_response["main"]["humidity"]
wind_speed = json_response["wind"]["speed"]

print("--------------------------------------------------------")
print(f"Weather forcast of \"{city_name}\" at {formatted_time}")
print("--------------------------------------------------------")
print(f"Temperature (°C) : {city_temp}°C")
print(f"Weather Detail : {weather_detail}")
print(f"Humidity (%) : {humidity}%")
print(f"Wind Speed (kmph) : {wind_speed}kmph")
print(f"Date and Time: {formatted_time}")
print("--------------------------------------------------------")

data_dict = {
    "Date & Time" : [formatted_time],
    "City Name" : [city_name],
    "Temperature" : [city_temp],
    "Weather Details" : [weather_detail],
    "Humidity" : [humidity],
    "Wind Speed" : [wind_speed] 
}
csv_file = "Weather Today"
data_frame = pd.DataFrame(data_dict)

if os.path.exists(csv_file):
    #File already exists, appending new rows
    existing_df = pd.read_csv(csv_file)
    updated_df = pd.concat([existing_df, data_frame], ignore_index= True)
else:
    updated_df = data_frame
updated_df.to_csv(csv_file, index=False)
print(f"Weather report saved into \"{csv_file}\"")


# csv_file = "py-project-three/weather_now.csv"
# csv_exists = os.path.exists(csv_file)
# weather_row =[formatted_time, city_name, city_temp, weather_detail, humidity, wind_speed]

# with open(csv_file, mode="a", newline="") as fhand:
#     #Now we can append rows to csv file
#     write = csv.writer(fhand)
#     if not csv_exists:
#         write.writerow(["Date & Time", "City Name", "Temperature (°C)", "Weather Details", "Humidity", "Wind Speed"])
#     write.writerow(weather_row)
# print(f"Weather Forcast saved to \"{csv_file}\"")    
    