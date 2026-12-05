import asyncio
import os

from claude_agent_sdk import (
    AssistantMessage,
    ClaudeAgentOptions,
    ClaudeSDKClient,
    TextBlock,
)
from dotenv import load_dotenv

load_dotenv()

if not os.environ.get("ANTHROPIC_API_KEY"):
    raise ValueError(
        "Anthropic API key is not set. Please set the ANTHROPIC_API_KEY environment variable."
    )
print("Anthropic API key is set.")

options = ClaudeAgentOptions(model="claude-haiku-4-5")


async def main():
    async with ClaudeSDKClient(options=options) as client:
        await client.query("Pollution in Delhi is a bigger health concern for the capital city!")
        async for message in client.receive_response():
            if isinstance(message, AssistantMessage):
                for block in message.content:
                    if isinstance(block, TextBlock):
                        print(block.text)


asyncio.run(main())
