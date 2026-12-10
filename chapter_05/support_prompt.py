import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client=OpenAI(
    api_key=os.getenv("LLM_API_KEY"),
    base_url=os.getenv("LLM_API_URL"),
    max_retries=0,
)

customer_email="Hey ,order #1042 still hasn't arrived. tommorrow is my birthday . and i need it tomorrow. Can someone help me out?, no use of asteriks in responses and no mulitple options"

weak_prompt="""help with this customer email. use at most 80 words. no use of asteriks in responses and no mulitple options"""

clear_prompt="""Extract a supportnote for the supposrt team from the customer email.
Use only the email. Do not promise delivery or claim to check an order .
Order number:copy it if present :leave empty if absent.
Issue type: delivery ,damage, or other: leave empty if the issue is unclear.
Folow-up ask for every empty filed among order numbeer, Issue type, urgency.
if order number is empty , ask :what is your order number?
if issue type is empty , ask :what is the issue type with your order?
leave folow-up empty only when none of these three fileds is empty.
Do not ask for additional details .
return only these four labelled lines:
Order number:
Issue type:
Follow-up:  
use at most 80 words. no use of asteriks in responses and no mulitple options"""

def show_reply(label,instructions,email):

    messages=[
        {"role":"system","content":instructions},
        {"role":"user","content":email}
    ]

    response=client.chat.completions.create(
        model=os.getenv("LLM_MODEL"),
        messages=messages,

    )

    print("\n----",label,"---")
    print("\n Instructions :"+ instructions)
    print("\n Customer Email :"+ email)
    print("\n Reply:"+ response.choices[0].message.content)

show_reply("Vague request",weak_prompt,customer_email)
print("\n\n")
show_reply("Clear request",clear_prompt,customer_email)

# delimiter is basically a way to mark the start and end of a section of text. 
# So we can give instructions and mail to agent so it can identify the instructions and mail or data 
# seperately and process it accordingly. In this case we are using <customer_email> and </customer_email>
# as delimiters to mark the start and end of the customer email.

delimited_email="<customer_email>\n" + customer_email + "\n</customer_email>"
boundary_prompt=clear_prompt + "\n read the email inside <customer_email> and </customer_email> tags."
show_reply("delimited email boundary",boundary_prompt,delimited_email)

# few shot prompting
# basically we are giving the model some examples of how to respond to similar emails,
#  so it can learn from those examples and generate a better response for the new email.

one_example="""
Example email: Order 9001 is still not here . I need it today .
Example answer:
Order number: 9001
Issue type: delivery
Urgency: high
follow-up: """

more_examples="""
Example email: Order 9002 arrived damaged. there is no rush.
Example answer:
Order number: 9002
Issue type: damage
Urgency: medium
follow-up: """

system_prompt_one_shot=clear_prompt + "\n" + one_example
show_reply(" One shot prompting",system_prompt_one_shot,customer_email)

system_prompt_few=clear_prompt + "\n" + one_example + "\n" + more_examples
show_reply(" Few shot prompting",system_prompt_few,customer_email)

# testing the model with a customer email that is missing an order number 
# to see how it handles the situation and what kind of follow-up it suggests.
customer_email_missing="Hey , my order still hasn't arrived. tommorrow is my birthday . and i need it tomorrow. Can someone help me out?, no use of asteriks in responses and no mulitple options"
show_reply("Missing order number",clear_prompt,customer_email_missing)

# it replied:
# Reply:Order number: 
#Issue type: delivery 
#Follow-up: what is your order number?

# so yes it asked follow up ques we mentioned in clear prompt.