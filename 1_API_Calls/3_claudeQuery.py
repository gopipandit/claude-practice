import asyncio

from claude_agent_sdk import AssistantMessage, ClaudeAgentOptions, TextBlock, query
from dotenv import load_dotenv

load_dotenv()


async def main():
    options = ClaudeAgentOptions(model="claude-haiku-4-5")

    async for message in query(prompt="Hello, how are you?", options=options):
        if isinstance(message, AssistantMessage):
            for block in message.content:
                if isinstance(block, TextBlock):
                    print(block.text)


asyncio.run(main())
