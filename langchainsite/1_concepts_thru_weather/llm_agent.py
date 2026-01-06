import os


from tools import get_city_from_ip, city_to_latlon, get_weather
from openai import OpenAI
import json
os.environ["OPENAI_API_KEY"] = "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"




client = OpenAI()

SYSTEM = """
You are a weather planner.

Use JSON only:

If you need location:
{"action":"get_city"}

If you need weather:
{"action":"get_weather","city":"Paris"}

If you are done:
{"final":"your answer"}
"""

def call_llm(messages):
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=messages,
        temperature=0
    )
    return response.choices[0].message.content


def main():
    memory = [{"role": "system", "content": SYSTEM}]
    memory.append({"role": "user", "content": input("> ")})

    while True:
        reply = call_llm(memory)
        print("LLM:", reply)

        try:
            data = json.loads(reply)
        except json.JSONDecodeError:
            print("❌ Model did not return valid JSON. Stopping.")
            break

        if data.get("action") == "get_city":
            city = get_city_from_ip()
            obs = f"City is {city}"

        elif data.get("action") == "get_weather":
            lat, lon = city_to_latlon(data["city"])
            weather = get_weather(lat, lon)
            obs = f"Weather: {weather}"

        elif "final" in data:
            print("\nFinal:", data["final"])
            break

        else:
            print("❌ Unknown action. Stopping.")
            break

        memory.append({"role": "assistant", "content": reply})
        memory.append({"role": "system", "content": obs})


if __name__ == "__main__":
    main()
