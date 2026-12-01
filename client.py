from dotenv import load_dotenv
import os

load_dotenv("key.env")

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY"), 
)
response = client.responses.create(
    model="gpt-5-nano",
    input="Write a one-sentence bedtime story about a unicorn."
)

print(response.output_text)



