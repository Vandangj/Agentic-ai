import os
from dotenv import load_dotenv
from openai import OpenAI


load_dotenv()

client = OpenAI(
    base_url=os.getenv("LLM_API_URL"),
    api_key=os.getenv("LLM_API_KEY"),
    max_retries=0,
)

response = client.chat.completions.create(
    model=os.getenv("LLM_MODEL"),
    messages=[
        {"role": "user", "content": "my name is vandan."}
    ],
    temperature=0.7,
)

print(response.choices[0].message.content)

