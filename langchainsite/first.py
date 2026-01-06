import os
from langchain.agents import create_agent

from langchain.tools import tool

os.environ["OPENAI_API_KEY"] = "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"

@tool
def get_weather(city: str) -> str:
    """Get weather for a given city."""
    return f"It's always sunny in {city}!"

agent = create_agent("gpt-4o-mini", tools=[get_weather],
    system_prompt="You are a helpful assistant")




# Run the agent
response = agent.invoke(
    {"messages": [{"role": "user", "content": "what is the weather in sf"}]}
)
print(response)
