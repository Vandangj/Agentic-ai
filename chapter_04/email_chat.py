import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    base_url=os.getenv("LLM_API_URL"),
    api_key=os.getenv("LLM_API_KEY"),
    max_retries=0,
    
)

system_message = {"role": "system", "content": "You are a helpful assistant you write consise content make "
"it friendly and in  paragraphs dont use asteriks in conversation."}
messages=[system_message]

while True:
    user_input = input("User: ")
    if user_input.lower() == "exit":
        break

    messages.append({"role": "user", "content": user_input})

    response = client.chat.completions.create(
        model=os.getenv("LLM_MODEL"),
        messages=messages,
    )

    reply= response.choices[0].message.content
    messages.append({"role": "assistant", "content": reply})
    print()
    print(f"Assistant: {reply}")

    print()
    print("continue the conversation or type 'exit' to quit.")

    
# this code snippet is a simple chat interface that allows a user to interact with an AI assistant. 
# The assistant is designed to provide concise and friendly responses in paragraph form, 
# without using asterisks. The conversation continues until the user types "exit".
# the flow goes as user inputs a message, the message is added to the conversation history,
# the assistant generates a response based on the entire conversation history,
# and the response is also added to the conversation history for context in future interactions.
# this continues until the user decides to exit the chat by typing "exit".``