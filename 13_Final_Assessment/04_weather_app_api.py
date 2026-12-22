"""Final Assessment 4: Weather App (API) using Python stdlib + Open-Meteo API.

Uses the free, no-API-key Open-Meteo Geocoding and Forecast APIs.
Requires internet access when run.
"""

import json
import urllib.error
import urllib.parse
import urllib.request

WEATHER_CODES = {
    0: "Clear sky",
    1: "Mainly clear",
    2: "Partly cloudy",
    3: "Overcast",
    45: "Fog",
    48: "Depositing rime fog",
    51: "Light drizzle",
    53: "Moderate drizzle",
    55: "Dense drizzle",
    61: "Slight rain",
    63: "Moderate rain",
    65: "Heavy rain",
    71: "Slight snow fall",
    73: "Moderate snow fall",
    75: "Heavy snow fall",
    80: "Slight rain showers",
    81: "Moderate rain showers",
    82: "Violent rain showers",
    95: "Thunderstorm",
    96: "Thunderstorm with slight hail",
    99: "Thunderstorm with heavy hail",
}


def fetch_json(url: str, timeout: int = 10) -> dict:
    request = urllib.request.Request(url, headers={"User-Agent": "PythonWeatherApp/1.0"})
    with urllib.request.urlopen(request, timeout=timeout) as response:
        return json.loads(response.read().decode("utf-8"))


def get_coordinates(city: str) -> dict | None:
    encoded = urllib.parse.quote(city)
    url = f"https://geocoding-api.open-meteo.com/v1/search?name={encoded}&count=1&language=en&format=json"
    data = fetch_json(url)
    results = data.get("results")
    if not results:
        return None
    return results[0]


def get_weather(latitude: float, longitude: float) -> dict:
    url = (
        "https://api.open-meteo.com/v1/forecast"
        f"?latitude={latitude}&longitude={longitude}"
        "&current=temperature_2m,relative_humidity_2m,apparent_temperature,weather_code,wind_speed_10m"
        "&timezone=auto"
    )
    return fetch_json(url)


def display_weather(location: dict, weather_data: dict) -> None:
    current = weather_data.get("current", {})
    units = weather_data.get("current_units", {})
    code = current.get("weather_code", -1)
    condition = WEATHER_CODES.get(code, f"Weather code {code}")

    name = location.get("name", "Unknown")
    country = location.get("country", "")
    admin = location.get("admin1", "")
    place = ", ".join(part for part in [name, admin, country] if part)

    print(f"\n=== Weather Report: {place} ===")
    print(f"  Condition   : {condition}")
    print(f"  Temperature : {current.get('temperature_2m')}{units.get('temperature_2m', '°C')}")
    print(f"  Feels Like  : {current.get('apparent_temperature')}{units.get('apparent_temperature', '°C')}")
    print(f"  Humidity    : {current.get('relative_humidity_2m')}{units.get('relative_humidity_2m', '%')}")
    print(f"  Wind Speed  : {current.get('wind_speed_10m')} {units.get('wind_speed_10m', 'km/h')}")
    print(f"  Local Time  : {current.get('time')} ({weather_data.get('timezone', 'UTC')})")


def main() -> None:
    print("=== WEATHER APP (Open-Meteo API) ===")
    while True:
        city = input("\nEnter city name (or 'q' to quit): ").strip()
        if city.lower() in {"q", "quit", "exit"}:
            print("Goodbye!")
            break
        if not city:
            print("Please enter a valid city name.")
            continue

        try:
            location = get_coordinates(city)
            if not location:
                print(f"City '{city}' not found. Try another name.")
                continue
            weather_data = get_weather(location["latitude"], location["longitude"])
            display_weather(location, weather_data)
        except urllib.error.HTTPError as err:
            print(f"API returned HTTP error {err.code}: {err.reason}")
        except urllib.error.URLError as err:
            print(f"Network error: {err.reason}")
        except (TimeoutError, json.JSONDecodeError) as err:
            print(f"Failed to retrieve weather data: {err}")


if __name__ == "__main__":
    main()
