# Create a weather text alert that runs twice a day. Once in the morning,
# and another later in the day. (8:00 AM and 2:00 PM)

import os
from dotenv import load_dotenv
import requests
import schedule
import time

# Keys needed for accessing api and seding notifications
load_dotenv()
api_url1 = os.getenv("API_URL_1")
api_url2 = os.getenv("API_URL_2")
ntfy_key = os.getenv("NTFY_URL")

# Access api and weather for 2 locations
# Location 1
response_1 = requests.get(api_url1)
first_dict = response_1.json()
primary_weather = first_dict["weather"][0]["main"]
weather_description = first_dict["weather"][0]["description"]
weather_temp = first_dict["main"]["temp"]
weather_feels_like = first_dict["main"]["feels_like"]
weather_humidity = first_dict["main"]["humidity"]

# Location 2
response_2 = requests.get(api_url2)
second_dict = response_2.json()
primary_weather_2 = second_dict["weather"][0]["main"]
weather_description_2 = second_dict["weather"][0]["description"]
weather_temp_2 = second_dict["main"]["temp"]
werather_feels_like_2 = second_dict["main"]["feels_like"]
weather_humidity_2 = second_dict["main"]["humidity"]

# Setup text alert of the weather info
msg_to_send = f"""
Location 1:
   Weather: {primary_weather}
   Weather Description: {weather_description}
   Temp: {weather_temp}
   Feels like: {weather_feels_like}
   Humidity: {weather_humidity}

Location 2:
   Weather: {primary_weather_2}
   Weather Description: {weather_description_2}
   Temp: {weather_temp_2}
   Feels like: {werather_feels_like_2}
   Humidity: {weather_humidity_2}"""

# Set it to run at the two specific times of day
def job():
    print("Sending the notification now.")
    requests.post(ntfy_key, data=msg_to_send.encode("utf-8"))

schedule.every().day.at("09:00").do(job)
schedule.every().day.at("14:00").do(job)

while True:
    schedule.run_pending()
    time.sleep(1800)