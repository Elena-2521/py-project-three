#Python Project: 3  "Weather Forcast Pyhton App"
# (Version-1)
import requests
import os

city_name = input("Enter the name of city: ")
api_key = os.environ["current_weather_data"]

api_req_link = f"https://api.openweathermap.org/data/2.5/weather?q={city_name}&appid={api_key}"

api_response = requests.get(api_req_link)
json_response = api_response.json()

# print(json_response)

if json_response["cod"] == '404':
    print(f"Invalid city: {city_name}. Please check your city name.")

else:
    city_temp_cel = ((json_response["main"]["temp"]) - 273.15)
    weather_descp = json_response["weather"][0]["description"]
    city_humid = json_response["main"]["humidity"]
    city_wind_speed = json_response["wind"]["speed"]
    
    print("*****************************************")
    print(f"Weather Forcast of {city_name.upper()}")
    print("*****************************************")
    print("\n")
    print(f"Temperature : {city_temp_cel:.2f}°C")
    print(f"Weather Explained : {weather_descp.capitalize()}")
    print(f"Humidity : {city_humid}%")
    print(f"Wind Speed : {city_wind_speed}kmph")
    print("\n")
    print("*****************************************")
    
    


