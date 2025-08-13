import openai
from config import OPENAI_API_KEY

openai.api_key = OPENAI_API_KEY

response = openai.ChatCompletion.create(
    model="gpt-3.5-turbo",
    messages=[{"role": "user", "content": "Hello! Testing my OpenAI API key."}]
)

print(response.choices[0].message["content"])
