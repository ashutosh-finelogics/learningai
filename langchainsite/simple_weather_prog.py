import requests
import geocoder

OPENWEATHER_API_KEY = "YOUR_API_KEY_HERE"


# ---------- ENVIRONMENT ----------
def get_city_from_ip() -> str:
    g = geocoder.ip("me")
    return g.city


def get_weather(city: str) -> dict:
    url = "https://api.openweathermap.org/data/2.5/weather"
    params = {
        "q": city,
        "appid": OPENWEATHER_API_KEY,
        "units": "metric"
    }
    r = requests.get(url, params=params)
    r.raise_for_status()
    return r.json()


# ---------- REASONING ----------
def should_take_umbrella(weather: dict) -> bool:
    description = weather["weather"][0]["description"]
    return "rain" in description.lower()


def is_cold(weather: dict) -> bool:
    temp = weather["main"]["temp"]
    return temp < 15


def interpret_user_question(question: str) -> str:
    q = question.lower()
    if "umbrella" in q:
        return "umbrella"
    if "cold" in q or "jacket" in q:
        return "cold"
    if "weather" in q:
        return "weather"
    return "weather"


# ---------- MAIN LOOP ----------
def main():
    print("Ask me about the weather (e.g., 'Should I take an umbrella?')")

    question = input("> ").strip()
    if not question:
        print("No input.")
        return

    intent = interpret_user_question(question)

    print("Detecting your location...")
    city = get_city_from_ip()
    print(f"Detected city: {city}")

    print("Fetching weather...")
    weather = get_weather(city)

    description = weather["weather"][0]["description"]
    temp = weather["main"]["temp"]

    if intent == "umbrella":
        if should_take_umbrella(weather):
            print(f"Yes, take an umbrella ☔ — it's {description}.")
        else:
            print(f"No need for an umbrella — it's {description}.")
    elif intent == "cold":
        if is_cold(weather):
            print(f"Yes, it's cold ({temp}°C). Take a jacket 🧥.")
        else:
            print(f"No, it's warm ({temp}°C). No jacket needed 😄.")
    else:
        print(f"The weather in {city} is {description} at {temp}°C.")


if __name__ == "__main__":
    main()
