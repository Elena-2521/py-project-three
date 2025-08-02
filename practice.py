# # parser_demo.py
# import argparse

# # Step 1: Create parser object
# parser = argparse.ArgumentParser(description="Weather Forecast App Argument Parser")

# # Step 2: Add arguments
# parser.add_argument("--start_date", type=str, help="Start date in YYYY-MM-DD")
# parser.add_argument("--end_date", type=str, help="End date in YYYY-MM-DD")
# parser.add_argument("--location", type=str, help="City name or coordinates")

# # Step 3: Parse arguments
# args = parser.parse_args()

# # Step 4: Use the arguments
# print("Start Date:", args.start_date)
# print("End Date:", args.end_date)
# print("Location:", args.location)


# # python practice.py --start_date 2025-07-01 --end_date 2025-07-05 --location Islamabad



# filename: weather_args.py

# import argparse

# parser = argparse.ArgumentParser(description="Weather data argument parser")

# parser.add_argument('--start_date', type=str, help='Start date (YYYY-MM-DD)')
# parser.add_argument('--end_date', type=str, help='End date (YYYY-MM-DD)')
# parser.add_argument('--location', type=str, help='Location for weather data')

# args = parser.parse_args()

# print("Start Date:", args.start_date)
# print("End Date:", args.end_date)
# print("Location:", args.location)



# #Calculator
# import argparse
# parser = argparse.ArgumentParser(description="Calculator app argument parser")


# #These are positional arguments (num_one/ num_two/ op) we must provide them in CLI
# #Otherwise error message shows up 
# parser.add_argument('--num_one', type=int, help= "Integer number one")
# parser.add_argument('--num_two', type=int, help= "Integer number two")
# parser.add_argument('--op', type=str, help= "Operator (+ - * /)", choices=["add", "sub", "mul", "div"])

# args = parser.parse_args()

# print(args.num_one)
# print(args.num_two)
# print(args.op)

# num1 = args.num_one
# num2 = args.num_two
# oper = args.op
# result = None

# if oper == 'add':
#     result = num1 + num2
# elif oper == 'sub':
#     result = num1 - num2
# elif oper == 'mul':
#     result = num1 * num2
# elif oper == 'div':
#     result = num1 / num2
# # else:
# #     print(f"Unsupported operator!")

# print(f"Result = {result}")

# #Optional arguments:  starts with (--)
# #Using optional arguments we get a clarity of which arguments are we passing
# #we can change the order
# #a clear help message
# #we can skip some arguments if we want, it'll still work, we will get results like (None) 
######################################################################
# #User Greeting in relevant languages

# import argparse

# parser = argparse.ArgumentParser(description="User Greeting in relevant languages arg parser")

# parser.add_argument("--name", type=str, required=True, help='Name of the user')
# parser.add_argument("--lang", type=str, default="en", help='The language user speaks', choices=['en', 'french', 'spanish', 'turkish'])

# args = parser.parse_args()

# user_name = args.name 
# user_lang = args.lang 

# greetings = {
#     "en": f"Hello, {user_name}!",
#     "french": f"Bonjour, {user_name}!",
#     "spanish": f"Hola, {user_name}!",
#     "turkish": f"Mirhiba, {user_name}!" 
# }

# print(greetings[user_lang])


# # if user_lang == 'en':
# #     greetings = f"Hello {user_name}!"
# # elif user_lang == 'french':
# #     greetings = f"Bonjour {user_name}!"
# # elif user_lang == 'spanish':
# #     greetings = f"Hola {user_name}!"
# # elif user_lang == 'turkish':
# #     greetings = f"Mirhiba {user_name}!"
    
# # print(greetings)


# #required=True	Forces the user to provide this argument
# #default='english'	Fills in a value if user doesn't provide one
# #nargs='+'	Allows multiple values (like a list of columns)
# #choices	Limits user to certain options

###############################################################

# import argparse
# import pandas as pd
# parser = argparse.ArgumentParser(description="Export specific columns to a CSV file")

# parser.add_argument("--file_name", required=True, help="Name of the csv file")
# parser.add_argument("--columns", nargs='+', required=True, help="List of columns to be exported to CSV file")

# args = parser.parse_args()

# data = {
#     "name": ['Alina', 'Rose', 'Jennie', 'Jisoo', 'Lisa'],
#     "age": [22, 28, 29, 30, 28],
#     "rate": [30, 85, 80, 70, 70],
# }
# data_frame = pd.DataFrame(data)
# columns = args.columns
# file_name = args.file_name

# try:
#     data_frame[columns].to_csv(file_name, index=False)
#     print(f"Exporting {columns} to a CSV file {file_name}")
# except KeyError as e:
#     print(f"One or more columns not found in data: {e}")
    

