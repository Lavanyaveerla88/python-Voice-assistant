import requests

API_KEY = "f009ebe4f7c1d89608a3ceecbefe6904"
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

city = input("Enter city name: ").strip()

params = {
    "q": city + ",IN",
    "appid": API_KEY,
    "units": "metric"
}

response = requests.get(BASE_URL, params=params)
data = response.json()

if data.get("cod") == 200:
    print("Temperature:", data["main"]["temp"], "°C")
    print("Humidity:", data["main"]["humidity"], "%")
    print("Condition:", data["weather"][0]["description"])
else:
    print("Error:", data.get("message"))


