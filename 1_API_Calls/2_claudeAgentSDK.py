from claude_agent_sdk import ClaudeSDKClient, ClaudeAgentOptions
import asyncio
from dotenv import load_dotenv
load_dotenv()
import os


if os.environ['ANTHROPIC_API_KEY']:
    print("Anthropic API key is set.")
else:
    raise ValueError("Anthropic API key is not set. Please set the ANTHROPIC_API_KEY environment variable.")

options = ClaudeAgentOptions(
    model="claude-haiku-4-5"
)


async def main():

    async with ClaudeSDKClient(options=options) as client:
        # Set the model to use for the conversation
        # await client.set_model("claude-haiku-4-5")
        await client.query("Hello, how are you?")
        async for message in client.receive_response():
            print(message)


asyncio.run(main())