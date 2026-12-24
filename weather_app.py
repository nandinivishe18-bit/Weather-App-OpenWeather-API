
import os
import time
import requests

from dotenv import load_dotenv
from datetime import datetime
from collections import defaultdict


# Load API key from .env
load_dotenv()

API_KEY = os.getenv("OPENWEATHER_KEY")

BASE_URL = "https://api.openweathermap.org/data/2.5"

TIMEOUT = 10
CACHE_DURATION = 300  # 5 minutes

# Store recent results to avoid unnecessary API requests
weather_cache = {}


def fetch_api_data(endpoint, city):
    """Fetch data from the OpenWeather API."""

    if not API_KEY:
        print("\nAPI key missing!")
        print("Add OPENWEATHER_KEY to your .env file.")
        return None

    cache_key = (endpoint, city.lower())
    current_time = time.time()

    # Check whether a recent result is available
    if cache_key in weather_cache:
        saved_time, saved_data = weather_cache[cache_key]

        if current_time - saved_time < CACHE_DURATION:
            print("(Using recently saved weather data)")
            return saved_data

    url = f"{BASE_URL}/{endpoint}"

    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }

    try:
        response = requests.get(
            url,
            params=params,
            timeout=TIMEOUT
        )

        if response.status_code == 404:
            print("\nCity not found. Check the spelling and try again.")
            return None

        if response.status_code == 401:
            print("\nInvalid or inactive API key.")
            print("Check your key or wait for a new key to activate.")
            return None

        response.raise_for_status()

        data = response.json()

        # Save successful result in cache
        weather_cache[cache_key] = (current_time, data)

        return data

    except requests.exceptions.Timeout:
        print("\nRequest timed out. Please try again.")

    except requests.exceptions.ConnectionError:
        print("\nNetwork problem. Check your internet connection.")

    except requests.exceptions.HTTPError as error:
        print("\nAPI request failed:", error)

    except requests.exceptions.RequestException as error:
        print("\nRequest error:", error)

    except ValueError:
        print("\nCould not read the API response.")

    return None


def get_current_weather(city):
    """Get and display current weather information."""

    data = fetch_api_data("weather", city)

    if not data:
        return

    # Extract useful information safely
    city_name = data.get("name", city)

    main = data.get("main", {})
    temperature = main.get("temp", "N/A")
    feels_like = main.get("feels_like", "N/A")
    humidity = main.get("humidity", "N/A")

    weather_list = data.get("weather", [])
    description = "Not available"

    if weather_list:
        description = weather_list[0].get(
            "description", "Not available"
        )

    wind = data.get("wind", {})
    wind_speed = wind.get("speed", "N/A")

    print("\n" + "=" * 45)
    print(f"       CURRENT WEATHER: {city_name.upper()}")
    print("=" * 45)

    print(f"Temperature : {temperature} °C")
    print(f"Feels Like  : {feels_like} °C")
    print(f"Humidity    : {humidity}%")
    print(f"Condition   : {description.title()}")
    print(f"Wind Speed  : {wind_speed} m/s")

    print("=" * 45)


def get_five_day_forecast(city):
    """Fetch and display one forecast entry per day."""

    data = fetch_api_data("forecast", city)

    if not data:
        return

    forecast_list = data.get("list", [])

    if not forecast_list:
        print("\nForecast information is unavailable.")
        return

    # Group forecast entries by date
    daily_forecasts = defaultdict(list)

    for item in forecast_list:
        date_text = item.get("dt_txt", "")

        if not date_text:
            continue

        try:
            forecast_datetime = datetime.strptime(
                date_text, "%Y-%m-%d %H:%M:%S"
            )
        except ValueError:
            continue

        date_key = forecast_datetime.date()

        daily_forecasts[date_key].append(item)

    print("\n" + "=" * 65)
    print("                     FIVE-DAY FORECAST")
    print("=" * 65)

    print(f"{'DATE':<15}{'TEMP':<15}{'CONDITION'}")
    print("-" * 65)

    # Select the forecast closest to 12:00 for each day
    today = datetime.now().date()
    displayed_days = 0

    for forecast_date, entries in sorted(daily_forecasts.items()):

        # Skip today's remaining forecast entries
        if forecast_date <= today:
            continue

        selected = min(
            entries,
            key=lambda item: abs(
                datetime.strptime(
                    item["dt_txt"], "%Y-%m-%d %H:%M:%S"
                ).hour - 12
            )
        )

        temperature = selected.get(
            "main", {}
        ).get("temp", "N/A")

        weather_items = selected.get("weather", [])
        description = "Not available"

        if weather_items:
            description = weather_items[0].get(
                "description", "Not available"
            )

        date_display = forecast_date.strftime("%d-%m-%Y")

        print(
            f"{date_display:<15}"
            f"{str(temperature) + ' °C':<15}"
            f"{description.title()}"
        )

        displayed_days += 1

        if displayed_days == 5:
            break

    if displayed_days == 0:
        print("No upcoming forecast days were available.")

    print("=" * 65)


def main():
    """Main application."""

    print("\n" + "=" * 45)
    print("        LIVE WEATHER APPLICATION")
    print("          Powered by OpenWeather")
    print("=" * 45)

    if not API_KEY:
        print("\nAPI key not found.")
        print("Please add OPENWEATHER_KEY to your .env file.")
        return

    while True:

        city = input(
            "\nEnter city name (press Enter to exit): "
        ).strip()

        if not city:
            print("\nThank you for using the Weather App!")
            break

        print(f"\nFetching weather for {city}...")

        get_current_weather(city)
        get_five_day_forecast(city)


if __name__ == "__main__":
    main()
