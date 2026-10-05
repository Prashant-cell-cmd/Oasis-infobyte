import requests
from config import API_KEY


# Get weather information
def get_weather(city):
    url = "https://api.openweathermap.org/data/2.5/weather"

    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }

    response = requests.get(url, params=params)

    if response.status_code == 200:
        data = response.json()

        temperature = data["main"]["temp"]
        humidity = data["main"]["humidity"]
        condition = data["weather"][0]["description"]
        wind_speed = data["wind"]["speed"]

        print("\n------ Weather Information ------")
        print("City:", city)
        print("Temperature:", temperature, "°C")
        print("Humidity:", humidity, "%")
        print("Condition:", condition)
        print("Wind Speed:", wind_speed, "m/s")

    elif response.status_code == 404:
        print("City not found.")

    elif response.status_code == 401:
        print("Invalid API key.")

    else:
        print("Unable to get weather information.")


# Main program
city = input("Enter city name: ").strip()

if city == "":
    print("City name cannot be empty.")
else:
    get_weather(city)