from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()  # Load OPENAI_API_KEY from .env
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

try:
    response = client.chat.completions.create(
        model="gpt-4o-mini",  # cheaper & fast test model
        messages=[{"role": "user", "content": "What is 12 * 13?"}],
    )
    print("API Key works! Response:")
    print(response.choices[0].message.content)

except Exception as e:
    print("Something went wrong:")
    print(e)
