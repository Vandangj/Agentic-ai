import os
from dotenv import load_dotenv
from openai import OpenAI


load_dotenv()

client = OpenAI(
    base_url=os.getenv("LLM_API_URL"),
    api_key=os.getenv("LLM_API_KEY"),
    max_retries=0,
)

request = ("generate me an instagram caption for nike shoes airforce in maximum 12 words.")

input_tokenprice = 0.01  # Example price per token
output_tokenprice = 0.02  # Example price per token

input_tokens = 0
output_tokens = 0

for temperature in [0.1, 1.0]:
    for run in range(3):    
        response = client.chat.completions.create(
            model=os.getenv("LLM_MODEL"),
            messages=[
                {"role": "user", "content": request}
            ],
            temperature=temperature,
            max_tokens=15
        )
        input_tokens += response.usage.prompt_tokens
        output_tokens += response.usage.completion_tokens    

        print(f"Temperature: {temperature}")
        print(response.choices[0].message.content)
        print()
    input_cost = input_tokens * input_tokenprice
    output_cost = output_tokens * output_tokenprice
    print(f"Input Tokens: {input_tokens}, Input Cost: ${input_cost:.4f}")
    print(f"Output Tokens: {output_tokens}, Output Cost: ${output_cost:.4f}")



# Temperature as a parameter decides the randomness of response.
# A higher temperature (e.g., 0.8) will make the output more random,
# while a lower temperature (e.g., 0.2) will make it more focused and deterministic.
# max tokens parameter controls the maximum number of tokens (words or word pieces) 

# 0.1 to 0.5 genrates same response, 0.6 to 0.9 generates different responses, 
# 1.0 generates random responses sometimes not even accurate or approximate answers.

# that the model can generate in its response.   