import requests
import geocoder

def get_city_from_ip():
    g = geocoder.ip("me")
    return g.city

def city_to_latlon(city: str):
    url = "https://nominatim.openstreetmap.org/search"
    params = {"q": city, "format": "json"}
    r = requests.get(url, params=params, headers={"User-Agent": "agent"})
    data = r.json()
    print(data)
    if not data:
        return None, None
    return float(data[0]["lat"]), float(data[0]["lon"])

def get_weather(lat, lon):
    url = "https://api.open-meteo.com/v1/forecast"
    params = {"latitude": lat, "longitude": lon, "current_weather": True}
    r = requests.get(url, params=params)
    return r.json()["current_weather"]
