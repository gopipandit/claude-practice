from claude_agent_sdk import AssistantMessage, ResultMessage, query, ClaudeAgentOptions
from dotenv import load_dotenv
load_dotenv()
import asyncio
import os

prompt = "Create one python script called 'my_script.py' which will find prime numbers between 1 and 100. The script should print the prime numbers to the console." 

options = ClaudeAgentOptions(
    model="claude-sonnet-5",
    allowed_tools = ['Read', 'Write', 'Edit'],
    permission_mode = 'acceptEdits',
    cwd = '.',  # Current working directory,
    system_prompt = "You are a pro Python Developer.",
    max_turns = 30,
    effort = 'medium',
    env={
    "ANTHROPIC_AUTH_TOKEN": os.environ["EURI_API_KEY"],
    "ANTHROPIC_BASE_URL": "https://api.euron.one/api/v1/euri"
    }
)


async def main():

    claude_query = query(
        prompt = prompt,
        options = options
    )

    async for message in claude_query:

        # Print human-readable output
        if isinstance(message, AssistantMessage):
            for block in message.content:
                if hasattr(block, "text"):
                    print(block.text)  # Claude's reasoning
                elif hasattr(block, "name"):
                    print(f"Tool: {block.name}")  # Tool being called
        elif isinstance(message, ResultMessage):
            print(f"Done: {message.subtype}")  # Final result

asyncio.run(main())