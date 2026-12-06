from anthropic import Anthropic
from dotenv import load_dotenv
import os
import json
from datetime import datetime
load_dotenv()

client = Anthropic()


#Tools

#Weather Tool

def get_weather(location):
    """This tool fetches the current weather for a given location using the OpenWeatherMap API."""
    import requests
    api_key = os.getenv("OPENWEATHER_API_KEY")
    if not api_key:
        raise ValueError("OpenWeatherMap API key is not set. Please set the OPENWEATHER_API_KEY environment variable.")
    
    url = f"http://api.openweathermap.org/data/2.5/weather?q={location}&appid={api_key}&units=metric"
    response = requests.get(url, timeout=10)
    
    if response.status_code == 200:
        data = response.json()
        weather_description = data["weather"][0]["description"]
        temperature = data["main"]["temp"]
        return f"The current weather in {location} is {weather_description} with a temperature of {temperature}°C."
    else:
        try:
            reason = response.json().get("message", response.text)
        except ValueError:
            reason = response.text
        return f"Could not fetch weather for {location} (HTTP {response.status_code}: {reason})"



def get_current_datetime() -> dict:
    """Returns the current local date and time."""
    now = datetime.now()

    return {
        "current_datetime": now.strftime("%Y-%m-%d %H:%M:%S")
    }


# Tool Definition
tools = [
    {
        "name": "get_weather",
        "description": (
            "Returns weather information for a given city, "
            "including temperature, weather conditions, humidity "
            "and wind speed. Use this tool when the user asks "
            "about weather in a specific location. "
            "The tool uses OpenWeather API to get the informations and it is live data."
        ),
        "input_schema": {
            "type": "object",
            "properties": {
                "location": {
                    "type": "string",
                    "description": "City name, e.g. Bangalore, London or Singapore"
                }
            },
            "required": ["location"]
        }
    },
    {
        "name": "get_current_datetime",
        "description": (
            "Returns the current system date and time. "
            "Use this tool when the user asks about the current "
            "date, time or both."
        ),
        "input_schema": {
            "type": "object",
            "properties": {},
            "required": []
        }
    }
]



user_input = input("Enter your query: ")

messages = [
    {
        "role": "user",
        "content": user_input
    }
]

while True:

    response = client.messages.create(
        model="claude-sonnet-5",
        max_tokens=1500,
        tools=tools,
        messages=messages
    )

    # print("This is the user_input message:", messages)

    messages.append({
        "role": "assistant",
        "content": response.content
    })

    tool_results = []

    for block in response.content:

        if block.type == "tool_use":

            if block.name == "get_weather":
                result = get_weather(block.input["location"])

            elif block.name == "get_current_datetime":
                result = get_current_datetime()

            else:
                result = {"error": "Unknown tool"}

            tool_results.append({
                "type": "tool_result",
                "tool_use_id": block.id,
                "content": json.dumps(result)
            })

    if tool_results:

        messages.append({
            "role": "user",
            "content": tool_results
        })

    else:

        for block in response.content:
            if block.type == "text":
                print("\nClaude:", block.text)

        break


# if __name__ == "__main__":
#     result = get_weather("Bangalore")
#     cur_time = get_current_datetime()
#     print(result, cur_time)