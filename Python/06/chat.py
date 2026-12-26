# Adds to system prompt.

from openai import OpenAI

client = OpenAI()

user_prompt = input("Prompt: ")
system_prompt = "Limit your answers to one sentence. Pretend you`re a helpful assistant."

response = client.responses.create(
    input=user_prompt,
    instructions=system_prompt,
    model=""
)

print(response.output_text)


