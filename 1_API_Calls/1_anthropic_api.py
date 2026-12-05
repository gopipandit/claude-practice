# pip install openai
import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(
    api_key=os.environ["EURI_API_KEY"],
    base_url="https://api.euron.one/api/v1/euri",
)

# resp = client.chat.completions.create(
#     model="claude-sonnet-5-5",
#     messages=[
#         {"role": "system", "content": "You are a helpful assistant."},
#         {"role": "user", "content": "Write a haiku about the ocean."},
#     ],
#     temperature=0.7,
# )
# print(resp.choices[0].message.content)

stream = client.chat.completions.create(
    model="claude-sonnet-5-5",
    messages=[
        {"role": "system", "content": "You are an automobile expert"},
        {"role": "user", "content": "Which car engine is better for City, a turbocharged or naturally aspirated"},
    ],
    stream=True,
)

for chunk in stream:
    content = chunk.choices[0].delta.content
    if content:
        print(content, end="", flush=True)