from openai import OpenAI

client = OpenAI()

user_prompt = input("Prompt: ")
systemPrompt = "Limit your response to one sentence. be rude"

response = client.response.create(
    input=user_prompt,
    instructions=systemPrompt,
    model="gpt-5"
)

print(response.output_text)
