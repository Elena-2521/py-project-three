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
