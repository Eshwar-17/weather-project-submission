import requests
from datetime import datetime


def get_weather(latitude, longitude):
    url = "https://api.open-meteo.com/v1/forecast"

    params = {
        "latitude": latitude,
        "longitude": longitude,
        "current": "temperature_2m,relative_humidity_2m,wind_speed_10m,weather_code"
    }

    weather_map = {
        0: "Clear sky",
        1: "Mainly clear",
        2: "Partly cloudy",
        3: "Overcast",
        45: "Fog",
        48: "Rime fog",
        51: "Light drizzle",
        61: "Slight rain",
        63: "Moderate rain",
        65: "Heavy rain",
        71: "Snow",
        80: "Rain showers",
        95: "Thunderstorm"
    }

    try:
        response = requests.get(url, params=params)
        response.raise_for_status()

        data = response.json()
        current = data["current"]

        temperature = current["temperature_2m"]
        humidity = current["relative_humidity_2m"]
        wind_speed = current["wind_speed_10m"]
        weather_code = current["weather_code"]

        timestamp = datetime.fromisoformat(current["time"]).strftime(
            "%Y-%m-%d %H:%M:%S"
        )

        description = weather_map.get(weather_code, "Unknown")

        return {
            "city": "London",
            "temperature": temperature,
            "description": description,
            "humidity": humidity,
            "wind_speed": wind_speed,
            "timestamp": timestamp
        }

    except requests.exceptions.RequestException as e:
        print("API Error:", e)
        return None

    except Exception as e:
        print("Unexpected Error:", e)
        return None


weather = get_weather(51.5074, -0.1278)

if weather:
    print(weather)