
from dotenv import load_dotenv
from groq import Groq
import os

# Load API key
load_dotenv()

# Initialize Groq client
client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

# Send request to the LLM
response = client.chat.completions.create(
    model="openai/gpt-oss-20b",
    messages=[
        {
            "role": "user",
            "content": "Explain what an online shopping FAQ assistant does in two sentences."
        }
    ]
)

# Display response
answer = response.choices[0].message.content

print("Groq LLM Response:")
print(answer)
