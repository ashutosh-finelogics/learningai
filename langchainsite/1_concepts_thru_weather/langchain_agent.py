

import os
os.environ["OPENAI_API_KEY"] = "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"

from tools import get_city_from_ip, city_to_latlon, get_weather
from langchain.tools import tool
from langchain.chat_models import init_chat_model
from langchain.agents import create_agent


@tool
def get_city():
    """Get the user's city based on their IP address."""
    return get_city_from_ip()


@tool
def get_weather_for_city(city: str):
    """Get the current weather for a given city."""
    lat, lon = city_to_latlon(city)
    return get_weather(lat, lon)


model = init_chat_model("gpt-4o-mini", temperature=0)

agent = create_agent(
    model=model,
    tools=[get_city, get_weather_for_city],
    system_prompt="You are a helpful weather assistant."
)


def main():
    while True:
        q = input("> ")
        if q.lower() == "exit":
            break

        result = agent.invoke({"messages": [{"role": "user", "content": q}]})

        # Extract only the assistant's reply
        if "messages" in result and result["messages"]:
            print(result["messages"][-1].content)
        elif "output" in result:
            print(result["output"])
        else:
            print(result)


if __name__ == "__main__":
    main()
