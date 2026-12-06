import os
import requests
import asyncio

from datetime import datetime
from dotenv import load_dotenv

from claude_agent_sdk import (
    ClaudeSDKClient,
    ClaudeAgentOptions,
    create_sdk_mcp_server,
    tool,
    AssistantMessage,
    UserMessage,
    TextBlock,
    ToolUseBlock,
    ToolResultBlock,
    ResultMessage
)

load_dotenv()


# ==========================================
# 1. Tool Definitions
# ==========================================

@tool(
    "get_weather",
    "Fetch the current weather for a given location",
    {"location": str}
)
async def get_weather(args):

    location = args["location"]
    api_key = os.getenv("OPENWEATHER_API_KEY")

    if not api_key:
        raise ValueError("OPENWEATHER_API_KEY is not set.")

    url = "https://api.openweathermap.org/data/2.5/weather"

    params = {
        "q": location,
        "appid": api_key,
        "units": "metric"
    }

    try:
        response = await asyncio.to_thread(
            requests.get,
            url,
            params=params,
            timeout=10
        )

        if response.status_code == 200:

            data = response.json()

            weather_description = data["weather"][0]["description"]
            temperature = data["main"]["temp"]

            result = (
                f"The current weather in {location} is "
                f"{weather_description} with a temperature "
                f"of {temperature}°C."
            )

        else:
            reason = response.json().get("message", response.text)

            result = (
                f"Could not fetch weather for {location}. "
                f"Reason: {reason}"
            )

    except (requests.RequestException, ValueError) as e:
        result = f"Weather API error: {str(e)}"

    return {
        "content": [
            {"type": "text", "text": result}
        ]
    }


@tool(
    "get_current_datetime",
    "Get the current local date and time",
    {}
)
async def get_current_datetime(args):

    now = datetime.now()

    return {
        "content": [
            {
                "type": "text",
                "text": now.strftime("%Y-%m-%d %H:%M:%S")
            }
        ]
    }


# ==========================================
# 2. Create MCP Server
# ==========================================

custom_server = create_sdk_mcp_server(
    name="custom_tools",
    version="1.0.0",
    tools=[
        get_weather,
        get_current_datetime
    ]
)


# ==========================================
# 3. Agent Configuration
# ==========================================

options = ClaudeAgentOptions(

    model="claude-sonnet-5",

    system_prompt=(
        "You are a helpful assistant. "
        "Use the available tools to answer user questions. "
        "Always use the weather tool for current weather "
        "and the datetime tool for current date and time. "
        "Never fabricate real-time information."
    ),

    mcp_servers={
        "custom_tools": custom_server
    },

    tools=[],

    allowed_tools=[
        "mcp__custom_tools__get_weather",
        "mcp__custom_tools__get_current_datetime"
    ],

    permission_mode="default",

    max_turns=10,

    env={
        "ANTHROPIC_AUTH_TOKEN": os.environ["EURI_API_KEY"],
        "ANTHROPIC_BASE_URL": "https://api.euron.one/api/v1/euri"
    }
)


# ==========================================
# 4. Main Function
# ==========================================

async def main():

    user_input = input("Enter your query: ")

    async with ClaudeSDKClient(options=options) as client:

        await client.query(user_input)

        async for message in client.receive_response():

            if isinstance(message, AssistantMessage):

                for block in message.content:

                    if isinstance(block, TextBlock):
                        print(f"\nClaude: {block.text}")

                    elif isinstance(block, ToolUseBlock):
                        print(f"\nTool Use: {block.name}")
                        print(f"Tool Input: {block.input}")

            elif isinstance(message, UserMessage):

                if isinstance(message.content, list):

                    for block in message.content:

                        if isinstance(block, ToolResultBlock):
                            print(f"\nTool Result: {block.content}")

            elif isinstance(message, ResultMessage):

                print(f"\nExecution completed.")
                print(f"Duration: {message.duration_ms} ms")
                print(f"Number of turns: {message.num_turns}")


# ==========================================
# 5. Entry Point
# ==========================================

if __name__ == "__main__":
    asyncio.run(main())