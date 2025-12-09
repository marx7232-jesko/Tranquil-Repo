import requests

# -----------------------
# Replace with your API key
API_KEY = "21a9bd9a548144ed9bc81227250912"
BASE_URL = "http://api.weatherapi.com/v1/forecast.json"
# -----------------------

def get_weather(location):
    params = {
        "key": API_KEY,
        "q": location,
        "days": 3,       # 3-day forecast
        "aqi": "no",
        "alerts": "no"
    }

    try:
        response = requests.get(BASE_URL, params=params)
        data = response.json()

        if "error" in data:
            print("Error:", data['error']['message'])
            return

        # Current weather
        current = data['current']
        print(f"\n--- Current Weather in {location.capitalize()} ---")
        print(f"Temperature: {current['temp_c']}°C")
        print(f"Condition: {current['condition']['text']}")
        print(f"Wind Speed: {current['wind_kph']} km/h")
        print(f"Humidity: {current['humidity']}%")
        print(f"Precipitation: {current['precip_mm']} mm")
        print(f"Cloud cover: {current['cloud']}%")

        # Forecast
        forecast = data['forecast']['forecastday']
        print(f"\n--- 3-Day Forecast ---")
        for day in forecast:
            date = day['date']
            condition = day['day']['condition']['text']
            max_temp = day['day']['maxtemp_c']
            min_temp = day['day']['mintemp_c']
            precip = day['day']['totalprecip_mm']
            moon_phase = day['astro']['moon_phase']

            print(f"\nDate: {date}")
            print(f"Condition: {condition}")
            print(f"Max Temp: {max_temp}°C, Min Temp: {min_temp}°C")
            print(f"Precipitation: {precip} mm")
            print(f"Moon Phase: {moon_phase}")

    except Exception as e:
        print("An error occurred:", e)

if __name__ == "__main__":
    print("🌦️ Welcome to the Weather & Climate App 🌦️")
    country = input("Enter your country or city: ")
    get_weather(country)
