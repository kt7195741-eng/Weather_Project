import requests
from datetime import datetime

def get_weather(api_key, city):
    try:
        base_url = "http://api.openweathermap.org/data/2.5/weather?"
        complete_url = f"{base_url}q={city}&appid={api_key}&units=metric"
        response = requests.get(complete_url)
        response.raise_for_status()  # Raise exception for invalid response
        data = response.json()
        return data
    except requests.exceptions.RequestException as e:
        print("Error fetching weather data:", e)
        return None

def get_forecast(api_key, city):
    try:
        base_url = "http://api.openweathermap.org/data/2.5/forecast?"
        complete_url = f"{base_url}q={city}&appid={api_key}&units=metric"
        response = requests.get(complete_url)
        response.raise_for_status()  # Raise exception for invalid response
        data = response.json()
        return data
    except requests.exceptions.RequestException as e:
        print("Error fetching forecast data:", e)
        return None

def display_weather_and_forecast(api_key, city):
    current_weather = get_weather(api_key, city)
    if current_weather is None:
        print("Failed to retrieve current weather data. Please check your input.")
        return

    forecast = get_forecast(api_key, city)
    if forecast is None:
        print("Failed to retrieve forecast data. Please check your input.")
        return

    # Display current weather
    print("Current Weather in", city)
    print("Temperature:", current_weather.get('main', {}).get('temp'), "°C")
    print("Description:", current_weather.get('weather', [{}])[0].get('description'))
    print()

    # Display forecast for next 24 hours
    print("Forecast for next 24 hours in", city)
    for entry in forecast.get('list', []):
        forecast_time = datetime.utcfromtimestamp(entry.get('dt', 0)).strftime('%Y-%m-%d %H:%M:%S')
        if forecast_time.startswith(datetime.utcnow().strftime('%Y-%m-%d')):
            print("Time:", forecast_time)
            print("Temperature:", entry.get('main', {}).get('temp'), "°C")
            print("Description:", entry.get('weather', [{}])[0].get('description'))
            print()

    # Advice based on weather
    current_temp = current_weather.get('main', {}).get('temp')
    if current_temp is not None:
        if current_temp > 25:
            print("It's warm outside! Consider wearing light clothing and stay hydrated.")
        elif current_temp < 10:
            print("It's cold outside! Don't forget to bundle up.")
        else:
            print("The weather is moderate. Enjoy your day!")
    else:
        print("Unable to determine current temperature.")

if __name__ == "__main__":
    api_key = "e6a77a7b15a7e167ccf3858d56a8b70d"
    city = input("Enter city name: ")
    display_weather_and_forecast(api_key, city)
