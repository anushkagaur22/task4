import requests

print("---- WEATHER FORECAST APPLICATION ----")

city = input("Enter city name: ")

API_KEY = "YOUR_API_KEY_HERE"  # Replace with your OpenWeather API key

url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

response = requests.get(url)
data = response.json()

if data["cod"] == 200:
    print("\nWeather Details")
    print("----------------")
    print("City:", city)
    print("Temperature:", data["main"]["temp"], "°C")
    print("Humidity:", data["main"]["humidity"], "%")
    print("Wind Speed:", data["wind"]["speed"], "m/s")
    print("Condition:", data["weather"][0]["description"])
else:
    print("City not found or invalid input.")
