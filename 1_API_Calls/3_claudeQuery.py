from claude_agent_sdk import query, ClaudeAgentOptions
import asyncio
from dotenv import load_dotenv
load_dotenv()
import os

async def main():
    user_message = "Hello, how are you?"
    options = ClaudeAgentOptions(
        model="claude-haiku-4-5"
    )


    claude_query = query(
        prompt = user_message,
        options=options
    )

    async for message in claude_query:
        print(message)

asyncio.run(main())