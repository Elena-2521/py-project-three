#Python Project: 3  "Weather Forcast Pyhton App"
# (Version-2)
#Used "csv module" for storing Weather Report to csv file
import requests
import os
from datetime import datetime
import csv

city_name = input("Enter the name of city: ").lower()
api_key = os.environ["current_weather_data"]

api_req_link = f"https://api.openweathermap.org/data/2.5/weather?q={city_name}&appid={api_key}"

api_response = requests.get(api_req_link)
json_response = api_response.json()

# print(json_response)

if json_response["cod"] == '404':
    print(f"Invalid city: {city_name}. Please check your city name.")

else:
    #Date and Time
    now = datetime.now()
    formatted_time = now.strftime("%Y-%m-%d %H:%M:%S")
    city_temp_cel = ((json_response["main"]["temp"]) - 273.15)
    weather_descp = json_response["weather"][0]["description"]
    city_humid = json_response["main"]["humidity"]
    city_wind_speed = json_response["wind"]["speed"]
        
    print("*****************************************")
    print(f"Weather Forcast of \"{city_name.upper()}\" at {formatted_time}")
    print("*****************************************")
    print("\n")
    print(f"Temperature : {city_temp_cel:.2f}°C")
    print(f"Weather Explained : {weather_descp.capitalize()}")
    print(f"Humidity : {city_humid}%")
    print(f"Wind Speed : {city_wind_speed}kmph")
    print(f"Date and Time: {formatted_time}")
    print("\n")
    print("*****************************************")
    
    #We name the file
    csv_file = "py-project-three/weather_forcast.csv"
    csv_row = [formatted_time, city_name.title(), f"{city_temp_cel:.2f}", weather_descp.capitalize(), city_humid, city_wind_speed]
    #We check if the file exists
    file_exists = os.path.exists(csv_file)
    #Write to csv (append mode)
    with open(csv_file, mode= "a", newline="" ) as fhand:
        # This is a function from the csv module that returns a writer object.
        # This object knows how to write rows into a CSV file.
        # You're assigning the writer object to a variable named write,
        # so that you can use it later to actually write rows.
        # enables to append rows to csv file
        write = csv.writer(fhand)
        #Write header only if file is new
        if not file_exists:
            write.writerow(["Date & Time", "City Name", "Temperature (°C)", "Weather Description", "Humidity (%)", "Wind Speed (kmph)" ])
        #otherwise write the row
        write.writerow(csv_row)
    print(f"Weather report saved to {csv_file}")
    
    
    


