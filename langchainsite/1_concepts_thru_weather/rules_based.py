from tools import get_city_from_ip, city_to_latlon, get_weather

def main():
    q = input("Ask about weather: ").lower()

    if "umbrella" in q or "rain" in q:
        intent = "umbrella"
    elif "cold" in q or "jacket" in q:
        intent = "cold"
    else:
        intent = "weather"

    city = input("Enter city (blank = auto): ").strip()
    if not city:
        city = get_city_from_ip()

    lat, lon = city_to_latlon(city)
    weather = get_weather(lat, lon)

    print("Fetched weather:", weather)

    temp = weather["temperature"]

    if intent == "umbrella":
        print("Rain info unavailable from API.")
    elif intent == "cold":
        print("Cold" if temp < 15 else "Warm")
    else:
        print(f"{city}: {temp}°C")

if __name__ == "__main__":
    main()
